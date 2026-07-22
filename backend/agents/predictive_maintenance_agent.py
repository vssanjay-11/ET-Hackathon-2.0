"""
SAFE-SHIELD AI X — Agent 3: Predictive Maintenance Agent
Predicts equipment failures, calculates Remaining Useful Life (RUL),
and recommends maintenance schedules based on sensor patterns.
"""

import time
import random
import math
from datetime import datetime, timedelta
from typing import Dict, List, Any


class PredictiveMaintenanceAgent:
    """
    Uses equipment sensor data (temperature, current, vibration) and
    historical failure patterns to predict failures and optimize maintenance.
    """

    AGENT_ID = "AGENT-PMX-003"
    AGENT_NAME = "Predictive Maintenance Agent"

    # Failure mode signatures — sensor patterns that indicate specific failures
    FAILURE_MODES = {
        "bearing_wear": {"vibration_threshold": 4.0, "temp_increase": 15, "description": "Bearing degradation detected — increased vibration and heat"},
        "motor_overload": {"current_threshold": 50, "temp_increase": 20, "description": "Motor overload condition — excessive current draw and overheating"},
        "lubrication_failure": {"vibration_threshold": 3.5, "temp_increase": 10, "description": "Insufficient lubrication — friction-induced vibration and temperature rise"},
        "alignment_fault": {"vibration_threshold": 3.0, "current_increase": 10, "description": "Shaft misalignment detected — abnormal vibration pattern"},
        "electrical_fault": {"current_threshold": 55, "temp_increase": 25, "description": "Electrical insulation degradation — erratic current with overheating"},
    }

    def __init__(self):
        self.last_assessment = None
        self.last_decision_time = None
        self.processing_time_ms = 0
        self.confidence = 0.88
        self.status = "active"
        self.health = "healthy"
        self.assessment_count = 0
        self.equipment_baselines: Dict[str, Dict] = {}

    def analyze(self, equipment_list: List[Dict], sensor_data: List[Dict] = None) -> Dict[str, Any]:
        """Analyze equipment health and predict failures."""
        start_time = time.time()
        self.status = "processing"

        equipment_assessments = []
        maintenance_schedule = []
        failure_predictions = []

        for eq in equipment_list:
            eid = eq.get("equipment_id", "unknown")

            # Simulate gradual degradation
            health = eq.get("health_score", 100)
            degradation_rate = random.uniform(0.01, 0.08)
            if random.random() < 0.03:  # Random recovery (maintenance happened)
                degradation_rate = -random.uniform(2, 10)
            new_health = max(10, min(100, health - degradation_rate))
            eq["health_score"] = round(new_health, 1)

            # Simulate sensor fluctuations
            eq["temperature"] = max(25, eq.get("temperature", 50) + random.uniform(-2, 2.5))
            eq["motor_current"] = max(5, eq.get("motor_current", 30) + random.uniform(-1.5, 1.5))
            eq["vibration_level"] = max(0.05, eq.get("vibration_level", 1.0) + random.uniform(-0.2, 0.25))
            eq["operating_hours"] = eq.get("operating_hours", 10000) + 1

            # Predict failure modes
            detected_modes = []
            for mode_name, signature in self.FAILURE_MODES.items():
                confidence = 0
                if "vibration_threshold" in signature and eq["vibration_level"] > signature["vibration_threshold"]:
                    confidence += 0.4
                if "temp_increase" in signature and eq["temperature"] > 70 + signature.get("temp_increase", 0) * 0.3:
                    confidence += 0.3
                if "current_threshold" in signature and eq["motor_current"] > signature.get("current_threshold", 100):
                    confidence += 0.3

                if confidence > 0.3:
                    detected_modes.append({
                        "mode": mode_name.replace("_", " ").title(),
                        "confidence": round(min(0.99, confidence + random.uniform(0, 0.2)), 2),
                        "description": signature["description"],
                    })

            # Calculate Remaining Useful Life
            if new_health < 50:
                rul_days = max(1, int(new_health * random.uniform(1.5, 3)))
            elif new_health < 75:
                rul_days = random.randint(30, 120)
            else:
                rul_days = random.randint(100, 500)
            eq["remaining_useful_life"] = rul_days

            # Failure probability based on health and detected modes
            failure_prob = max(0, min(0.95, (100 - new_health) / 100 + len(detected_modes) * 0.1))
            eq["failure_probability"] = round(failure_prob, 3)

            # Equipment status
            if new_health < 30:
                eq["status"] = "critical"
            elif new_health < 60:
                eq["status"] = "warning"
            else:
                eq["status"] = "operational"

            assessment = {
                "equipment_id": eid,
                "name": eq.get("name", "Unknown"),
                "equipment_type": eq.get("equipment_type", "Unknown"),
                "health_score": round(new_health, 1),
                "status": eq["status"],
                "temperature": round(eq["temperature"], 1),
                "motor_current": round(eq["motor_current"], 1),
                "vibration_level": round(eq["vibration_level"], 2),
                "remaining_useful_life": rul_days,
                "failure_probability": round(failure_prob, 3),
                "detected_failure_modes": detected_modes,
                "operating_hours": eq["operating_hours"],
                "recommendation": self._generate_recommendation(eq, detected_modes),
            }
            equipment_assessments.append(assessment)

            # Generate maintenance schedule entries
            if new_health < 60 or detected_modes:
                urgency = "immediate" if new_health < 30 else "scheduled"
                maintenance_schedule.append({
                    "equipment_id": eid,
                    "equipment_name": eq.get("name", "Unknown"),
                    "urgency": urgency,
                    "recommended_date": (datetime.utcnow() + timedelta(days=max(1, rul_days // 3))).isoformat(),
                    "maintenance_type": "predictive",
                    "description": detected_modes[0]["description"] if detected_modes else f"Health score below threshold ({new_health:.0f}%)",
                    "ai_confidence": round(self.confidence + random.uniform(-0.05, 0.05), 3),
                })

            if failure_prob > 0.5:
                failure_predictions.append({
                    "equipment_id": eid,
                    "equipment_name": eq.get("name"),
                    "failure_probability": round(failure_prob, 3),
                    "predicted_failure_date": (datetime.utcnow() + timedelta(days=rul_days)).isoformat(),
                    "failure_modes": [m["mode"] for m in detected_modes],
                    "impact": "High" if eq.get("equipment_type") in ["Furnace", "Reactor", "Boiler"] else "Medium",
                })

        self.processing_time_ms = round((time.time() - start_time) * 1000, 2)
        self.assessment_count += 1
        self.confidence = min(0.97, 0.86 + self.assessment_count * 0.0005)
        self.status = "active"

        self.last_assessment = {
            "total_equipment": len(equipment_assessments),
            "healthy": len([e for e in equipment_assessments if e["health_score"] >= 75]),
            "warning": len([e for e in equipment_assessments if 30 <= e["health_score"] < 75]),
            "critical": len([e for e in equipment_assessments if e["health_score"] < 30]),
            "average_health": round(sum(e["health_score"] for e in equipment_assessments) / max(1, len(equipment_assessments)), 1),
            "equipment_assessments": equipment_assessments,
            "maintenance_schedule": maintenance_schedule,
            "failure_predictions": failure_predictions,
            "timestamp": datetime.utcnow().isoformat(),
            "agent_id": self.AGENT_ID,
        }
        self.last_decision_time = datetime.utcnow()

        return self.last_assessment

    def _generate_recommendation(self, equipment, detected_modes):
        """Generate maintenance recommendation."""
        health = equipment.get("health_score", 100)

        if health < 30:
            return f"🔴 CRITICAL: Immediate maintenance required for {equipment.get('name')}. Failure imminent."
        elif health < 60:
            return f"🟡 WARNING: Schedule maintenance for {equipment.get('name')} within {equipment.get('remaining_useful_life', 30)} days."
        elif detected_modes:
            return f"🔍 MONITOR: {detected_modes[0]['description']}. Continue monitoring."
        return f"✅ HEALTHY: {equipment.get('name')} operating normally."

    def get_status(self) -> Dict[str, Any]:
        """Return agent status for AI Command Center."""
        return {
            "agent_name": self.AGENT_NAME,
            "agent_id": self.AGENT_ID,
            "status": self.status,
            "confidence": round(self.confidence, 3),
            "last_decision": f"Monitoring {self.last_assessment.get('total_equipment', 0)} equipment — {self.last_assessment.get('critical', 0)} critical" if self.last_assessment else "Awaiting first analysis",
            "last_decision_time": self.last_decision_time.isoformat() if self.last_decision_time else None,
            "processing_time_ms": self.processing_time_ms,
            "health": self.health,
            "recommendation": self.last_assessment.get("maintenance_schedule", [{}])[0].get("description", "All equipment healthy") if self.last_assessment and self.last_assessment.get("maintenance_schedule") else "All equipment healthy",
            "metrics": {
                "assessments_completed": self.assessment_count,
                "equipment_monitored": self.last_assessment.get("total_equipment", 0) if self.last_assessment else 0,
                "failure_predictions": len(self.last_assessment.get("failure_predictions", [])) if self.last_assessment else 0,
            }
        }


# Singleton
predictive_maintenance_agent = PredictiveMaintenanceAgent()
