"""
SAFE-SHIELD AI X — Main Application Entry Point
FastAPI server with WebSocket, background simulation, and REST APIs.

Run: uvicorn main:app --reload --host 0.0.0.0 --port 8000
"""

import asyncio
import json
import random
from datetime import datetime
from contextlib import asynccontextmanager
from collections import deque

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from database import init_db, SessionLocal
from seed_data import seed_all
from models import Worker, Equipment, Permit, Incident
from simulator.sensor_simulator import sensor_simulator
from agents.decision_engine import decision_engine
from agents.alert_engine import alert_engine
from websocket_manager import ws_manager
from routes.auth import router as auth_router
from routes.api import router as api_router, set_app_state


# ─── Application State ────────────────────────────────────────────────────────
# Shared state between background simulation and API endpoints

app_state = {
    "sensor_data": {},
    "sensor_summary": {},
    "last_decision": {},
    "alert_summary": {},
    "worker_data": {},
    "maintenance_data": {},
    "compliance_data": {},
    "agent_statuses": [],
    "incidents": [],
    "history": {
        "gas": deque(maxlen=60),
        "temperature": deque(maxlen=60),
        "humidity": deque(maxlen=60),
        "equipment_health": deque(maxlen=60),
        "risk": deque(maxlen=60),
        "worker_safety": deque(maxlen=60),
        "incidents": deque(maxlen=60),
        "sensor_health": deque(maxlen=60),
    },
}

# In-memory entity caches (loaded from DB on startup)
workers_cache = []
equipment_cache = []
permits_cache = []
incidents_cache = []


# ─── Background Simulation Loop ──────────────────────────────────────────────

async def simulation_loop():
    """
    Main simulation loop — runs every 2 seconds.
    Updates sensors, runs AI agents, generates alerts, broadcasts via WebSocket.
    """
    global workers_cache, equipment_cache, permits_cache

    print("[SIM] [OK] Simulation loop started")

    while True:
        try:
            # 1. Update sensor simulation
            sensor_data = sensor_simulator.update()
            sensor_summary = sensor_simulator.get_summary()

            app_state["sensor_data"] = sensor_data
            app_state["sensor_summary"] = sensor_summary

            # 2. Run AI Decision Engine (orchestrates all agents)
            worker_dicts = [
                {
                    "worker_id": w.worker_id, "name": w.name, "role": w.role,
                    "zone": w.zone, "is_active": w.is_active, "shift": w.shift,
                    "ppe_status": w.ppe_status, "in_hazard_zone": w.in_hazard_zone,
                    "last_location_x": w.last_location_x, "last_location_y": w.last_location_y,
                    "fatigue_level": w.fatigue_level, "risk_score": w.risk_score,
                }
                for w in workers_cache
            ]
            equipment_dicts = [
                {
                    "equipment_id": e.equipment_id, "name": e.name,
                    "equipment_type": e.equipment_type, "zone": e.zone,
                    "status": e.status, "health_score": e.health_score,
                    "temperature": e.temperature, "motor_current": e.motor_current,
                    "vibration_level": e.vibration_level, "remaining_useful_life": e.remaining_useful_life,
                    "failure_probability": e.failure_probability, "operating_hours": e.operating_hours,
                }
                for e in equipment_cache
            ]
            permit_dicts = [
                {"permit_id": p.permit_id, "permit_type": p.permit_type,
                 "zone": p.zone, "status": p.status}
                for p in permits_cache
            ]

            decision = decision_engine.process_cycle(
                sensor_data=sensor_data.get("sensors", []),
                workers=worker_dicts,
                equipment=equipment_dicts,
                permits=permit_dicts,
                maintenance_active=any(e.get("status") == "warning" for e in equipment_dicts),
            )

            app_state["last_decision"] = decision
            app_state["agent_statuses"] = decision_engine.get_all_agent_statuses()

            # Update cached worker/equipment state from agent results
            worker_result = decision.get("agent_results", {}).get("worker_safety", {})
            maintenance_result = decision.get("agent_results", {}).get("predictive_maintenance", {})
            compliance_result = decision.get("agent_results", {}).get("compliance", {})

            app_state["worker_data"] = worker_result
            app_state["maintenance_data"] = maintenance_result
            app_state["compliance_data"] = compliance_result

            # Sync worker positions back to cache
            for wa in worker_result.get("worker_assessments", []):
                for w in workers_cache:
                    if w.worker_id == wa.get("worker_id"):
                        w.last_location_x = wa.get("location", {}).get("x", w.last_location_x)
                        w.last_location_y = wa.get("location", {}).get("y", w.last_location_y)
                        w.fatigue_level = wa.get("fatigue_level", w.fatigue_level)
                        w.risk_score = wa.get("risk_score", w.risk_score)
                        w.in_hazard_zone = wa.get("in_hazard_zone", w.in_hazard_zone)
                        w.ppe_status = wa.get("ppe_status", w.ppe_status)

            # Sync equipment state back to cache
            for ea in maintenance_result.get("equipment_assessments", []):
                for e in equipment_cache:
                    if e.equipment_id == ea.get("equipment_id"):
                        e.health_score = ea.get("health_score", e.health_score)
                        e.temperature = ea.get("temperature", e.temperature)
                        e.motor_current = ea.get("motor_current", e.motor_current)
                        e.vibration_level = ea.get("vibration_level", e.vibration_level)
                        e.status = ea.get("status", e.status)
                        e.remaining_useful_life = ea.get("remaining_useful_life", e.remaining_useful_life)
                        e.failure_probability = ea.get("failure_probability", e.failure_probability)

            # 3. Generate alerts
            new_alerts = alert_engine.process(sensor_data, decision)
            app_state["alert_summary"] = alert_engine.get_summary()

            # 4. Update history for charts
            timestamp = datetime.utcnow().isoformat()
            gas_sensors = [s for s in sensor_data.get("sensors", []) if "gas" in s.get("sensor_type", "")]
            avg_gas = sum(s["value"] for s in gas_sensors) / max(1, len(gas_sensors)) if gas_sensors else 0
            temp_sensors = [s for s in sensor_data.get("sensors", []) if s.get("sensor_type") == "temperature"]
            avg_temp = sum(s["value"] for s in temp_sensors) / max(1, len(temp_sensors)) if temp_sensors else 0
            hum_sensors = [s for s in sensor_data.get("sensors", []) if s.get("sensor_type") == "humidity"]
            avg_hum = sum(s["value"] for s in hum_sensors) / max(1, len(hum_sensors)) if hum_sensors else 0

            app_state["history"]["gas"].append({"time": timestamp, "value": round(avg_gas, 2)})
            app_state["history"]["temperature"].append({"time": timestamp, "value": round(avg_temp, 1)})
            app_state["history"]["humidity"].append({"time": timestamp, "value": round(avg_hum, 1)})
            app_state["history"]["equipment_health"].append({"time": timestamp, "value": round(maintenance_result.get("average_health", 85), 1)})
            app_state["history"]["risk"].append({"time": timestamp, "value": round(decision.get("overall_risk_score", 0), 1)})
            app_state["history"]["worker_safety"].append({"time": timestamp, "value": round(worker_result.get("average_risk", 0), 1)})
            app_state["history"]["sensor_health"].append({"time": timestamp, "value": sensor_summary.get("online", 0)})

            # Convert deques to lists for JSON serialization in the state
            history_serializable = {}
            for key, dq in app_state["history"].items():
                history_serializable[key] = list(dq)
            app_state["history_serialized"] = history_serializable

            # 5. Broadcast via WebSocket
            ws_message = {
                "type": "full_update",
                "data": {
                    "kpis": {
                        "overall_risk_score": decision.get("overall_risk_score", 0),
                        "risk_level": decision.get("risk_level", "low"),
                        "active_workers": worker_result.get("active_workers", 0),
                        "workers_in_hazard_zone": worker_result.get("in_hazard_zone", 0),
                        "online_sensors": sensor_summary.get("online", 0),
                        "total_sensors": sensor_summary.get("total_sensors", 0),
                        "critical_alerts": app_state["alert_summary"].get("critical", 0),
                        "equipment_health": maintenance_result.get("average_health", 85),
                        "compliance_score": compliance_result.get("overall_compliance", 87),
                    },
                    "sensors": sensor_data.get("sensors", [])[:30],  # Limit for performance
                    "alerts": new_alerts[:5],
                    "risk_assessment": {
                        "overall_risk_score": decision.get("overall_risk_score", 0),
                        "risk_level": decision.get("risk_level", "low"),
                        "reasoning": decision.get("reasoning", ""),
                        "risk_categories": decision.get("risk_categories", {}),
                    },
                    "agent_statuses": app_state["agent_statuses"],
                },
                "timestamp": timestamp,
            }

            await ws_manager.broadcast(ws_message)

        except Exception as e:
            print(f"[SIM] ❌ Error in simulation loop: {e}")
            import traceback
            traceback.print_exc()

        await asyncio.sleep(2)  # Update every 2 seconds


# ─── Startup / Shutdown ──────────────────────────────────────────────────────

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan — initialize DB, seed data, start simulation."""
    print("[APP] [START] Starting SAFE-SHIELD AI X...")

    # Initialize database
    init_db()
    seed_all()

    # Load entities into cache
    global workers_cache, equipment_cache, permits_cache, incidents_cache
    db = SessionLocal()
    try:
        workers_cache = db.query(Worker).all()
        equipment_cache = db.query(Equipment).all()
        permits_cache = db.query(Permit).all()
        incidents_cache = db.query(Incident).all()

        # Populate incidents in app_state
        app_state["incidents"] = [
            {
                "incident_id": i.incident_id,
                "title": i.title,
                "description": i.description,
                "incident_type": i.incident_type,
                "severity": i.severity,
                "zone": i.zone,
                "status": i.status,
                "root_cause": i.root_cause,
                "corrective_action": i.corrective_action,
                "reported_by": i.reported_by,
                "assigned_to": i.assigned_to,
                "affected_workers": i.affected_workers,
                "equipment_involved": i.equipment_involved,
                "ai_analysis": i.ai_analysis,
                "timestamp": i.timestamp.isoformat() if i.timestamp else None,
            }
            for i in incidents_cache
        ]

        print(f"[APP] Loaded {len(workers_cache)} workers, {len(equipment_cache)} equipment, {len(permits_cache)} permits")
    finally:
        db.close()

    # Share state with routes
    set_app_state(app_state)

    # Start background simulation
    simulation_task = asyncio.create_task(simulation_loop())

    print("[APP] [OK] SAFE-SHIELD AI X is ready!")
    yield

    # Shutdown
    simulation_task.cancel()
    print("[APP] [STOP] Shutting down...")


# ─── FastAPI App ──────────────────────────────────────────────────────────────

app = FastAPI(
    title="SAFE-SHIELD AI X",
    description="AI-Powered Industrial Safety Intelligence Platform for Zero-Harm Operations",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS — allow frontend dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(auth_router)
app.include_router(api_router)


# ─── WebSocket Endpoint ──────────────────────────────────────────────────────

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time data streaming."""
    await ws_manager.connect(websocket)
    try:
        while True:
            # Keep connection alive, receive any client messages
            data = await websocket.receive_text()
            # Handle client commands if needed
            try:
                msg = json.loads(data)
                if msg.get("type") == "ping":
                    await ws_manager.send_personal(websocket, {"type": "pong"})
            except json.JSONDecodeError:
                pass
    except WebSocketDisconnect:
        ws_manager.disconnect(websocket)


# ─── Root ─────────────────────────────────────────────────────────────────────

@app.get("/")
async def root():
    return {
        "name": "SAFE-SHIELD AI X",
        "version": "1.0.0",
        "status": "operational",
        "description": "AI-Powered Industrial Safety Intelligence Platform",
        "api_docs": "/docs",
    }
