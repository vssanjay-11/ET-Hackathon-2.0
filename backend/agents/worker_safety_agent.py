"""
SAFE-SHIELD AI X — Agent 2: Worker Safety Intelligence Agent
Monitors worker location, PPE compliance, fatigue, and unsafe behavior
to produce individual and aggregate worker safety assessments.
"""

import time
import random
import math
from datetime import datetime
from typing import Dict, List, Any


class WorkerSafetyAgent:
    """
    Continuously monitors worker safety parameters including zone tracking,
    PPE compliance, fatigue levels, and behavioral anomalies.
    """

    AGENT_ID = "AGENT-WSI-002"
    AGENT_NAME = "Worker Safety Intelligence Agent"

    # Zone risk levels
    ZONE_RISK = {
        "Zone-A": 0.8,   # Blast furnace area
        "Zone-B": 0.5,
        "Zone-C": 0.6,   # Boiler area
        "Zone-D": 0.4,
        "Zone-E": 0.7,   # Chemical reactor area
        "Zone-F": 0.5,
        "Zone-G": 0.3,   # Lab/office area
    }

    HAZARD_ZONES = ["Zone-A", "Zone-C", "Zone-E"]

    def __init__(self):
        self.last_assessment = None
        self.last_decision_time = None
        self.processing_time_ms = 0
        self.confidence = 0.90
        self.status = "active"
        self.health = "healthy"
        self.assessment_count = 0
        self.worker_history: Dict[str, List[float]] = {}

    def analyze(self, workers: List[Dict], sensor_data: List[Dict] = None) -> Dict[str, Any]:
        """Analyze all worker safety parameters and return assessment."""
        start_time = time.time()
        self.status = "processing"

        worker_assessments = []
        high_risk_workers = []
        zone_occupancy = {}

        for worker in workers:
            if not worker.get("is_active", False):
                continue

            wid = worker.get("worker_id", "unknown")

            # Simulate dynamic worker movement
            worker["last_location_x"] = worker.get("last_location_x", 400) + random.uniform(-15, 15)
            worker["last_location_y"] = worker.get("last_location_y", 250) + random.uniform(-15, 15)
            worker["last_location_x"] = max(30, min(770, worker["last_location_x"]))
            worker["last_location_y"] = max(30, min(470, worker["last_location_y"]))

            # Simulate fatigue accumulation
            current_fatigue = worker.get("fatigue_level", 0)
            fatigue_delta = random.uniform(0.05, 0.3)
            if random.random() < 0.05:  # Random rest break
                fatigue_delta = -random.uniform(5, 15)
            worker["fatigue_level"] = max(0, min(100, current_fatigue + fatigue_delta))

            # Determine zone and hazard status
            zone = worker.get("zone", "Zone-G")
            in_hazard = zone in self.HAZARD_ZONES
            worker["in_hazard_zone"] = in_hazard

            # Random PPE violations (~2% chance)
            if random.random() < 0.02:
                worker["ppe_status"] = random.choice(["partial", "non-compliant"])
            elif random.random() < 0.1:
                worker["ppe_status"] = "compliant"

            # Calculate worker risk score
            risk_factors = {
                "zone_risk": self.ZONE_RISK.get(zone, 0.3) * 30,
                "ppe_risk": {"compliant": 0, "partial": 20, "non-compliant": 40}.get(worker.get("ppe_status"), 0),
                "fatigue_risk": worker["fatigue_level"] * 0.4,
                "hazard_zone_risk": 25 if in_hazard else 0,
            }

            # Simulated unsafe behavior detection (~1% chance)
            unsafe_behavior = None
            if random.random() < 0.01:
                unsafe_behavior = random.choice([
                    "Running in restricted area",
                    "Removed safety goggles",
                    "Bypassed safety barrier",
                    "Using phone in hazard zone",
                    "Not following designated pathway",
                ])
                risk_factors["behavior_risk"] = 30
            else:
                risk_factors["behavior_risk"] = 0

            total_risk = min(100, sum(risk_factors.values()))
            worker["risk_score"] = round(total_risk, 1)

            # Generate recommendation
            recommendation = self._generate_recommendation(worker, risk_factors, unsafe_behavior)

            assessment = {
                "worker_id": wid,
                "name": worker.get("name", "Unknown"),
                "zone": zone,
                "risk_score": round(total_risk, 1),
                "risk_level": self._risk_level(total_risk),
                "ppe_status": worker.get("ppe_status", "compliant"),
                "fatigue_level": round(worker["fatigue_level"], 1),
                "in_hazard_zone": in_hazard,
                "unsafe_behavior": unsafe_behavior,
                "recommendation": recommendation,
                "location": {"x": round(worker["last_location_x"], 1), "y": round(worker["last_location_y"], 1)},
            }

            worker_assessments.append(assessment)
            if total_risk > 60:
                high_risk_workers.append(assessment)

            # Track zone occupancy
            zone_occupancy[zone] = zone_occupancy.get(zone, 0) + 1

        self.processing_time_ms = round((time.time() - start_time) * 1000, 2)
        self.assessment_count += 1
        self.confidence = min(0.98, 0.88 + self.assessment_count * 0.0005)
        self.status = "active"

        self.last_assessment = {
            "total_workers": len(worker_assessments),
            "active_workers": len([w for w in worker_assessments]),
            "in_hazard_zone": len([w for w in worker_assessments if w["in_hazard_zone"]]),
            "high_risk_workers": len(high_risk_workers),
            "ppe_non_compliant": len([w for w in worker_assessments if w["ppe_status"] != "compliant"]),
            "high_fatigue": len([w for w in worker_assessments if w["fatigue_level"] > 70]),
            "average_risk": round(sum(w["risk_score"] for w in worker_assessments) / max(1, len(worker_assessments)), 1),
            "zone_occupancy": zone_occupancy,
            "worker_assessments": worker_assessments,
            "high_risk_details": high_risk_workers,
            "timestamp": datetime.utcnow().isoformat(),
            "agent_id": self.AGENT_ID,
        }
        self.last_decision_time = datetime.utcnow()

        return self.last_assessment

    def _risk_level(self, score):
        if score >= 75: return "critical"
        if score >= 50: return "high"
        if score >= 25: return "medium"
        return "low"

    def _generate_recommendation(self, worker, risk_factors, unsafe_behavior):
        """Generate safety recommendation for a worker."""
        recommendations = []

        if risk_factors.get("ppe_risk", 0) > 0:
            recommendations.append(f"PPE violation detected — ensure {worker.get('name')} wears all required PPE")
        if risk_factors.get("fatigue_risk", 0) > 30:
            recommendations.append(f"High fatigue ({worker['fatigue_level']:.0f}%) — recommend mandatory rest break")
        if risk_factors.get("hazard_zone_risk", 0) > 0:
            recommendations.append(f"Worker in hazard zone {worker.get('zone')} — verify valid work permit")
        if unsafe_behavior:
            recommendations.append(f"⚠️ Unsafe behavior: {unsafe_behavior} — immediate intervention required")

        if not recommendations:
            recommendations.append("Worker status normal — continue monitoring")

        return "; ".join(recommendations)

    def get_status(self) -> Dict[str, Any]:
        """Return agent status for AI Command Center."""
        return {
            "agent_name": self.AGENT_NAME,
            "agent_id": self.AGENT_ID,
            "status": self.status,
            "confidence": round(self.confidence, 3),
            "last_decision": f"Monitoring {self.last_assessment.get('total_workers', 0)} workers — {self.last_assessment.get('high_risk_workers', 0)} high risk" if self.last_assessment else "Awaiting first analysis",
            "last_decision_time": self.last_decision_time.isoformat() if self.last_decision_time else None,
            "processing_time_ms": self.processing_time_ms,
            "health": self.health,
            "recommendation": self.last_assessment.get("high_risk_details", [{}])[0].get("recommendation", "All workers safe") if self.last_assessment and self.last_assessment.get("high_risk_details") else "All workers safe",
            "metrics": {
                "assessments_completed": self.assessment_count,
                "workers_monitored": self.last_assessment.get("total_workers", 0) if self.last_assessment else 0,
                "high_risk_count": self.last_assessment.get("high_risk_workers", 0) if self.last_assessment else 0,
            }
        }


# Singleton
worker_safety_agent = WorkerSafetyAgent()
