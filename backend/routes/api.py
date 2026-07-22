"""
SAFE-SHIELD AI X — API Routes
All REST API endpoints for the platform.
Consolidated into a single file for cleaner imports.
"""

import random
from datetime import datetime, timedelta
from typing import Optional
from fastapi import APIRouter, Query

# These will be set by main.py after initialization
_app_state = {}

def set_app_state(state: dict):
    global _app_state
    _app_state = state

router = APIRouter(prefix="/api", tags=["Platform APIs"])


# ─── Dashboard ─────────────────────────────────────────────────────────────────

@router.get("/dashboard")
async def get_dashboard():
    """Get complete dashboard data including KPIs, alerts, risk, and agent statuses."""
    decision = _app_state.get("last_decision", {})
    sensor_summary = _app_state.get("sensor_summary", {})
    alert_summary = _app_state.get("alert_summary", {})
    worker_data = _app_state.get("worker_data", {})
    maintenance_data = _app_state.get("maintenance_data", {})
    compliance_data = _app_state.get("compliance_data", {})

    # Determine current shift
    hour = datetime.utcnow().hour
    if 6 <= hour < 14:
        shift = "Morning Shift (06:00 - 14:00)"
    elif 14 <= hour < 22:
        shift = "Afternoon Shift (14:00 - 22:00)"
    else:
        shift = "Night Shift (22:00 - 06:00)"

    return {
        "kpis": {
            "overall_risk_score": decision.get("overall_risk_score", 0),
            "risk_level": decision.get("risk_level", "low"),
            "current_shift": shift,
            "active_workers": worker_data.get("active_workers", 0),
            "workers_in_hazard_zone": worker_data.get("in_hazard_zone", 0),
            "online_sensors": sensor_summary.get("online", 0),
            "total_sensors": sensor_summary.get("total_sensors", 0),
            "critical_alerts": alert_summary.get("critical", 0),
            "total_alerts": alert_summary.get("total", 0),
            "equipment_health": maintenance_data.get("average_health", 85),
            "emergency_status": "Active" if decision.get("agent_results", {}).get("emergency_response", {}).get("emergency_active") else "All Clear",
            "plant_status": "Operational" if decision.get("risk_level") != "critical" else "Emergency",
            "compliance_score": compliance_data.get("overall_compliance", 87),
            "weather": {
                "temperature": round(random.uniform(28, 38), 1),
                "humidity": round(random.uniform(55, 75), 1),
                "condition": random.choice(["Clear", "Partly Cloudy", "Hazy"]),
                "wind_speed": round(random.uniform(5, 20), 1),
            },
            "timestamp": datetime.utcnow().isoformat(),
        },
        "recent_alerts": alert_summary.get("recent_alerts", [])[:10],
        "risk_assessment": {
            "overall_risk_score": decision.get("overall_risk_score", 0),
            "risk_level": decision.get("risk_level", "low"),
            "reasoning": decision.get("reasoning", "System initializing..."),
            "action_plan": decision.get("action_plan", []),
            "risk_categories": decision.get("risk_categories", {}),
        },
        "agent_statuses": _app_state.get("agent_statuses", []),
        "incident_timeline": _app_state.get("incidents", []),
        "quick_actions": [
            {"id": "evacuate", "label": "Emergency Evacuation", "icon": "alert-triangle", "color": "red"},
            {"id": "lockdown", "label": "Zone Lockdown", "icon": "lock", "color": "orange"},
            {"id": "drill", "label": "Start Safety Drill", "icon": "activity", "color": "blue"},
            {"id": "report", "label": "Generate Report", "icon": "file-text", "color": "green"},
            {"id": "broadcast", "label": "PA Broadcast", "icon": "radio", "color": "purple"},
            {"id": "muster", "label": "Muster Point Check", "icon": "users", "color": "teal"},
        ],
    }


# ─── Sensors ───────────────────────────────────────────────────────────────────

@router.get("/sensors")
async def get_sensors(zone: Optional[str] = None, sensor_type: Optional[str] = None):
    """Get current sensor readings, optionally filtered by zone or type."""
    sensor_data = _app_state.get("sensor_data", {})
    sensors = sensor_data.get("sensors", [])

    if zone:
        sensors = [s for s in sensors if s.get("zone") == zone]
    if sensor_type:
        sensors = [s for s in sensors if s.get("sensor_type") == sensor_type]

    summary = _app_state.get("sensor_summary", {})
    return {
        "total_sensors": summary.get("total_sensors", 0),
        "online": summary.get("online", 0),
        "offline": summary.get("offline", 0),
        "warning": summary.get("warning", 0),
        "critical": summary.get("critical", 0),
        "sensors": sensors,
    }


# ─── Risk ──────────────────────────────────────────────────────────────────────

@router.get("/risk")
async def get_risk():
    """Get current AI risk assessment from the Decision Engine."""
    decision = _app_state.get("last_decision", {})
    return {
        "overall_risk_score": decision.get("overall_risk_score", 0),
        "risk_level": decision.get("risk_level", "low"),
        "reasoning": decision.get("reasoning", "System initializing..."),
        "action_plan": decision.get("action_plan", []),
        "risk_categories": decision.get("risk_categories", {}),
        "agent_scores": decision.get("agent_scores", {}),
        "timestamp": decision.get("timestamp"),
    }


# ─── Workers ───────────────────────────────────────────────────────────────────

@router.get("/workers")
async def get_workers():
    """Get worker safety data from the Worker Safety Agent."""
    return _app_state.get("worker_data", {
        "total_workers": 0,
        "active_workers": 0,
        "in_hazard_zone": 0,
        "high_risk_workers": 0,
        "ppe_non_compliant": 0,
        "worker_assessments": [],
    })


# ─── Alerts ────────────────────────────────────────────────────────────────────

@router.get("/alerts")
async def get_alerts(severity: Optional[str] = None, limit: int = Query(20, le=100)):
    """Get recent alerts, optionally filtered by severity."""
    summary = _app_state.get("alert_summary", {})
    alerts = summary.get("recent_alerts", [])

    if severity:
        alerts = [a for a in alerts if a.get("severity") == severity]

    return {
        "total": summary.get("total", 0),
        "critical": summary.get("critical", 0),
        "high": summary.get("high", 0),
        "medium": summary.get("medium", 0),
        "low": summary.get("low", 0),
        "unacknowledged": summary.get("unacknowledged", 0),
        "recent_alerts": alerts[:limit],
    }


# ─── Incidents ─────────────────────────────────────────────────────────────────

@router.get("/incidents")
async def get_incidents():
    """Get incident history and timeline."""
    return {
        "incidents": _app_state.get("incidents", []),
        "total": len(_app_state.get("incidents", [])),
        "open": len([i for i in _app_state.get("incidents", []) if i.get("status") == "open"]),
        "resolved": len([i for i in _app_state.get("incidents", []) if i.get("status") in ["resolved", "closed"]]),
    }


# ─── Compliance ────────────────────────────────────────────────────────────────

@router.get("/compliance")
async def get_compliance():
    """Get compliance monitoring data."""
    return _app_state.get("compliance_data", {
        "overall_compliance": 0,
        "regulation_summaries": {},
        "violations": [],
        "recommendations": [],
    })


# ─── Maintenance ──────────────────────────────────────────────────────────────

@router.get("/maintenance")
async def get_maintenance():
    """Get predictive maintenance data."""
    return _app_state.get("maintenance_data", {
        "total_equipment": 0,
        "healthy": 0,
        "warning": 0,
        "critical": 0,
        "equipment_assessments": [],
        "maintenance_schedule": [],
        "failure_predictions": [],
    })


# ─── Reports ──────────────────────────────────────────────────────────────────

@router.get("/report")
async def get_report(report_type: str = "safety_summary"):
    """Generate a report based on current data."""
    decision = _app_state.get("last_decision", {})
    worker_data = _app_state.get("worker_data", {})
    maintenance_data = _app_state.get("maintenance_data", {})
    compliance_data = _app_state.get("compliance_data", {})
    alert_summary = _app_state.get("alert_summary", {})

    reports = {
        "safety_summary": {
            "title": "Daily Safety Summary Report",
            "summary": f"Overall risk level: {decision.get('risk_level', 'N/A').upper()}. "
                       f"{worker_data.get('active_workers', 0)} active workers monitored. "
                       f"{alert_summary.get('total', 0)} alerts generated. "
                       f"Compliance: {compliance_data.get('overall_compliance', 0):.1f}%.",
            "content": {
                "risk_assessment": decision.get("reasoning", ""),
                "action_plan": decision.get("action_plan", []),
                "worker_summary": {
                    "total": worker_data.get("total_workers", 0),
                    "in_hazard_zone": worker_data.get("in_hazard_zone", 0),
                    "ppe_violations": worker_data.get("ppe_non_compliant", 0),
                },
                "alerts": alert_summary,
                "equipment_health": maintenance_data.get("average_health", 0),
                "compliance": compliance_data.get("overall_compliance", 0),
            },
        },
        "incident": {
            "title": "Incident Report",
            "summary": f"{len(_app_state.get('incidents', []))} incidents on record.",
            "content": {"incidents": _app_state.get("incidents", [])},
        },
        "maintenance": {
            "title": "Maintenance Report",
            "summary": f"{maintenance_data.get('total_equipment', 0)} equipment monitored. {maintenance_data.get('critical', 0)} critical.",
            "content": {
                "equipment": maintenance_data.get("equipment_assessments", []),
                "schedule": maintenance_data.get("maintenance_schedule", []),
                "predictions": maintenance_data.get("failure_predictions", []),
            },
        },
        "compliance": {
            "title": "Compliance Report",
            "summary": f"Overall compliance: {compliance_data.get('overall_compliance', 0):.1f}%",
            "content": compliance_data,
        },
    }

    report = reports.get(report_type, reports["safety_summary"])
    return {
        "report_id": f"RPT-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}",
        "report_type": report_type,
        "title": report["title"],
        "generated_at": datetime.utcnow().isoformat(),
        "summary": report["summary"],
        "content": report["content"],
    }


# ─── Digital Twin ──────────────────────────────────────────────────────────────

@router.get("/digital-twin")
async def get_digital_twin():
    """Get complete digital twin state for the plant visualization."""
    worker_data = _app_state.get("worker_data", {})
    sensor_data = _app_state.get("sensor_data", {})
    maintenance_data = _app_state.get("maintenance_data", {})
    alert_summary = _app_state.get("alert_summary", {})

    # Worker positions
    workers = []
    for w in worker_data.get("worker_assessments", []):
        workers.append({
            "id": w.get("worker_id"),
            "name": w.get("name"),
            "x": w.get("location", {}).get("x", 400),
            "y": w.get("location", {}).get("y", 250),
            "zone": w.get("zone"),
            "risk_level": w.get("risk_level", "low"),
            "ppe_status": w.get("ppe_status", "compliant"),
            "in_hazard_zone": w.get("in_hazard_zone", False),
        })

    # Sensor positions (fixed layout positions)
    sensor_positions = {
        "Zone-A": [(120, 100), (180, 130), (150, 160)],
        "Zone-B": [(320, 100), (380, 130), (350, 160)],
        "Zone-C": [(520, 100), (580, 130), (550, 160)],
        "Zone-D": [(120, 300), (180, 330), (150, 360)],
        "Zone-E": [(320, 300), (380, 330), (350, 360)],
        "Zone-F": [(520, 300), (580, 330), (550, 360)],
        "Zone-G": [(700, 200), (720, 250), (700, 300)],
    }

    sensors = []
    for s in sensor_data.get("sensors", [])[:42]:  # Limit for performance
        zone = s.get("zone", "Zone-A")
        positions = sensor_positions.get(zone, [(400, 250)])
        idx = hash(s.get("sensor_id", "")) % len(positions)
        pos = positions[idx]
        sensors.append({
            "id": s["sensor_id"],
            "type": s["sensor_type"],
            "x": pos[0] + random.uniform(-20, 20),
            "y": pos[1] + random.uniform(-20, 20),
            "zone": zone,
            "value": s["value"],
            "unit": s["unit"],
            "status": s["status"],
        })

    # Equipment positions
    equipment = []
    eq_positions = [
        (130, 120), (330, 120), (530, 120), (130, 320),
        (330, 320), (530, 320), (700, 120), (700, 320),
        (230, 220), (430, 220), (630, 220), (130, 220),
    ]
    for i, eq in enumerate(maintenance_data.get("equipment_assessments", [])):
        pos = eq_positions[i % len(eq_positions)]
        equipment.append({
            "id": eq.get("equipment_id"),
            "name": eq.get("name"),
            "type": eq.get("equipment_type"),
            "x": pos[0],
            "y": pos[1],
            "health_score": eq.get("health_score", 100),
            "status": eq.get("status", "operational"),
        })

    # Zone definitions for the plant layout
    zones = [
        {"id": "Zone-A", "name": "Blast Furnace Area", "x": 50, "y": 50, "width": 200, "height": 180, "risk_level": "high"},
        {"id": "Zone-B", "name": "Kiln & Processing", "x": 270, "y": 50, "width": 200, "height": 180, "risk_level": "medium"},
        {"id": "Zone-C", "name": "Boiler & Utilities", "x": 490, "y": 50, "width": 200, "height": 180, "risk_level": "medium"},
        {"id": "Zone-D", "name": "Electrical & Cooling", "x": 50, "y": 260, "width": 200, "height": 180, "risk_level": "low"},
        {"id": "Zone-E", "name": "Chemical Reactor", "x": 270, "y": 260, "width": 200, "height": 180, "risk_level": "high"},
        {"id": "Zone-F", "name": "Fabrication & Assembly", "x": 490, "y": 260, "width": 200, "height": 180, "risk_level": "medium"},
        {"id": "Zone-G", "name": "Lab & Control Room", "x": 660, "y": 160, "width": 120, "height": 140, "risk_level": "low"},
    ]

    # Hazard zones (subset of zones with elevated risk)
    hazard_zones = [z for z in zones if z["risk_level"] in ["high"]]

    # Heat map data (7x5 grid)
    heat_map = []
    for row in range(5):
        heat_row = []
        for col in range(7):
            base_heat = random.uniform(0.1, 0.4)
            # Higher heat near hazard zones
            if col < 3 and row < 2:
                base_heat += random.uniform(0.2, 0.4)
            heat_row.append(round(min(1.0, base_heat), 2))
        heat_map.append(heat_row)

    # Emergency exits
    emergency_exits = [
        {"id": "EXIT-1", "x": 50, "y": 230, "label": "Exit A"},
        {"id": "EXIT-2", "x": 780, "y": 230, "label": "Exit B"},
        {"id": "EXIT-3", "x": 400, "y": 460, "label": "Main Exit"},
        {"id": "EXIT-4", "x": 400, "y": 30, "label": "North Exit"},
    ]

    # Evacuation paths
    evacuation_paths = [
        {"from": "Zone-A", "to": "EXIT-1", "points": [[150, 150], [100, 200], [50, 230]]},
        {"from": "Zone-E", "to": "EXIT-3", "points": [[370, 350], [400, 420], [400, 460]]},
        {"from": "Zone-C", "to": "EXIT-2", "points": [[590, 140], [700, 200], [780, 230]]},
        {"from": "Zone-B", "to": "EXIT-4", "points": [[370, 100], [400, 60], [400, 30]]},
    ]

    return {
        "workers": workers,
        "sensors": sensors,
        "equipment": equipment,
        "zones": zones,
        "hazard_zones": hazard_zones,
        "risk_zones": hazard_zones,
        "heat_map": heat_map,
        "emergency_exits": emergency_exits,
        "evacuation_paths": evacuation_paths,
        "alerts": alert_summary.get("recent_alerts", [])[:5],
        "timestamp": datetime.utcnow().isoformat(),
    }


# ─── AI Command Center ────────────────────────────────────────────────────────

@router.get("/agents")
async def get_agents():
    """Get status of all AI agents."""
    return {
        "agents": _app_state.get("agent_statuses", []),
        "decision_engine": {
            "cycle_count": _app_state.get("last_decision", {}).get("cycle_count", 0),
            "processing_time_ms": _app_state.get("last_decision", {}).get("processing_time_ms", 0),
        },
    }


# ─── Analytics ─────────────────────────────────────────────────────────────────

@router.get("/analytics")
async def get_analytics():
    """Get historical data for analytics charts."""
    history = _app_state.get("history", {})
    return {
        "gas_trend": history.get("gas", []),
        "temperature_trend": history.get("temperature", []),
        "humidity_trend": history.get("humidity", []),
        "equipment_health_trend": history.get("equipment_health", []),
        "risk_trend": history.get("risk", []),
        "worker_safety_trend": history.get("worker_safety", []),
        "incident_trend": history.get("incidents", []),
        "sensor_health_trend": history.get("sensor_health", []),
    }
