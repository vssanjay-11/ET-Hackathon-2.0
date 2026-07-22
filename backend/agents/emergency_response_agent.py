"""
SAFE-SHIELD AI X — Agent 4: Emergency Response Orchestrator
Automatically triggers emergency protocols based on risk assessments.
Coordinates alarm activation, suppression systems, notifications, and incident reporting.
"""

import time
import random
from datetime import datetime
from typing import Dict, List, Any


class EmergencyResponseAgent:
    """
    Autonomous emergency response orchestrator that activates safety systems
    based on AI risk assessments. Generates incident reports and coordinates
    multi-zone emergency protocols.
    """

    AGENT_ID = "AGENT-ERO-004"
    AGENT_NAME = "Emergency Response Orchestrator"

    # Emergency response protocols mapped to risk levels
    RESPONSE_PROTOCOLS = {
        "critical": {
            "alarm": True,
            "siren": True,
            "water_mist": True,
            "sprinkler": True,
            "exhaust_fan": True,
            "power_shutdown": True,
            "emergency_notification": True,
            "incident_report": True,
            "evacuation": True,
        },
        "high": {
            "alarm": True,
            "siren": True,
            "water_mist": False,
            "sprinkler": False,
            "exhaust_fan": True,
            "power_shutdown": False,
            "emergency_notification": True,
            "incident_report": True,
            "evacuation": False,
        },
        "medium": {
            "alarm": False,
            "siren": False,
            "water_mist": False,
            "sprinkler": False,
            "exhaust_fan": False,
            "power_shutdown": False,
            "emergency_notification": True,
            "incident_report": False,
            "evacuation": False,
        },
        "low": {
            "alarm": False,
            "siren": False,
            "water_mist": False,
            "sprinkler": False,
            "exhaust_fan": False,
            "power_shutdown": False,
            "emergency_notification": False,
            "incident_report": False,
            "evacuation": False,
        },
    }

    # Emergency system statuses
    SYSTEM_NAMES = {
        "alarm": "🔔 Plant Alarm System",
        "siren": "🚨 Emergency Siren",
        "water_mist": "💧 Water Mist System",
        "sprinkler": "🚿 Automatic Sprinkler",
        "exhaust_fan": "💨 Emergency Exhaust Fan",
        "power_shutdown": "⚡ Emergency Power Shutdown",
        "emergency_notification": "📱 Emergency Notification",
        "incident_report": "📋 Auto Incident Report",
        "evacuation": "🏃 Evacuation Protocol",
    }

    def __init__(self):
        self.last_assessment = None
        self.last_decision_time = None
        self.processing_time_ms = 0
        self.confidence = 0.95
        self.status = "active"
        self.health = "healthy"
        self.assessment_count = 0
        self.emergency_active = False
        self.active_responses: List[Dict] = []
        self.incident_log: List[Dict] = []

    def analyze(self, risk_assessment: Dict, sensor_data: List[Dict] = None,
                workers: List[Dict] = None) -> Dict[str, Any]:
        """
        Evaluate risk assessment and trigger appropriate emergency responses.

        Args:
            risk_assessment: Output from the Decision Engine or Compound Risk Agent
            sensor_data: Current sensor readings (for specific system activation)
            workers: Current worker positions (for evacuation routing)
        """
        start_time = time.time()
        self.status = "processing"

        risk_level = risk_assessment.get("risk_level", "low")
        risk_score = risk_assessment.get("risk_score", 0)

        # Get protocol for current risk level
        protocol = self.RESPONSE_PROTOCOLS.get(risk_level, self.RESPONSE_PROTOCOLS["low"])

        # Determine activated systems
        activated_systems = []
        system_statuses = {}
        for system, should_activate in protocol.items():
            system_statuses[system] = {
                "name": self.SYSTEM_NAMES.get(system, system),
                "activated": should_activate,
                "status": "ACTIVATED" if should_activate else "STANDBY",
                "timestamp": datetime.utcnow().isoformat() if should_activate else None,
            }
            if should_activate:
                activated_systems.append(self.SYSTEM_NAMES.get(system, system))

        # Emergency status
        self.emergency_active = risk_level in ["critical", "high"]

        # Generate emergency actions timeline
        actions_timeline = []
        if risk_level == "critical":
            actions_timeline = [
                {"time": "T+0s", "action": "Risk assessment received — CRITICAL level confirmed", "status": "completed"},
                {"time": "T+1s", "action": "Plant alarm and emergency siren activated", "status": "completed"},
                {"time": "T+2s", "action": "Fire suppression systems engaged (water mist + sprinkler)", "status": "completed"},
                {"time": "T+3s", "action": "Emergency exhaust fans activated for ventilation", "status": "completed"},
                {"time": "T+5s", "action": "Emergency power shutdown initiated in affected zone", "status": "completed"},
                {"time": "T+5s", "action": "Evacuation order issued — all workers notified", "status": "in_progress"},
                {"time": "T+10s", "action": "Emergency services notified (Fire, Ambulance)", "status": "in_progress"},
                {"time": "T+15s", "action": "Incident report auto-generated and filed", "status": "pending"},
                {"time": "T+30s", "action": "Head count verification at assembly points", "status": "pending"},
            ]
        elif risk_level == "high":
            actions_timeline = [
                {"time": "T+0s", "action": "Risk assessment received — HIGH level confirmed", "status": "completed"},
                {"time": "T+2s", "action": "Zone alarm activated — affected area", "status": "completed"},
                {"time": "T+5s", "action": "Safety team dispatched to affected zone", "status": "in_progress"},
                {"time": "T+10s", "action": "Exhaust ventilation increased", "status": "completed"},
                {"time": "T+15s", "action": "Incident report filed for investigation", "status": "pending"},
            ]

        # Affected zones and workers
        affected_zones = set()
        if sensor_data:
            for s in sensor_data:
                if s.get("status") in ["warning", "critical"]:
                    affected_zones.add(s.get("zone", "Unknown"))

        affected_workers = 0
        if workers:
            for w in workers:
                if w.get("zone") in affected_zones and w.get("is_active"):
                    affected_workers += 1

        # Generate auto incident if critical
        auto_incident = None
        if risk_level in ["critical", "high"]:
            auto_incident = {
                "incident_id": f"INC-AUTO-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}",
                "title": f"Emergency Response — {risk_level.upper()} Risk Level Detected",
                "description": risk_assessment.get("reasoning", "Automated emergency response triggered"),
                "severity": risk_level,
                "zones": list(affected_zones) or ["Multiple Zones"],
                "affected_workers": affected_workers,
                "systems_activated": [s for s, v in protocol.items() if v],
                "timestamp": datetime.utcnow().isoformat(),
                "status": "active",
            }
            self.incident_log.append(auto_incident)

        self.processing_time_ms = round((time.time() - start_time) * 1000, 2)
        self.assessment_count += 1
        self.status = "active"

        self.last_assessment = {
            "emergency_active": self.emergency_active,
            "risk_level": risk_level,
            "risk_score": risk_score,
            "activated_systems": activated_systems,
            "system_statuses": system_statuses,
            "actions_timeline": actions_timeline,
            "affected_zones": list(affected_zones),
            "affected_workers": affected_workers,
            "auto_incident": auto_incident,
            "total_incidents_generated": len(self.incident_log),
            "response_time_ms": self.processing_time_ms,
            "timestamp": datetime.utcnow().isoformat(),
            "agent_id": self.AGENT_ID,
        }
        self.last_decision_time = datetime.utcnow()

        return self.last_assessment

    def get_status(self) -> Dict[str, Any]:
        """Return agent status for AI Command Center."""
        emergency_text = "🔴 EMERGENCY ACTIVE" if self.emergency_active else "🟢 All Clear"
        return {
            "agent_name": self.AGENT_NAME,
            "agent_id": self.AGENT_ID,
            "status": "emergency" if self.emergency_active else self.status,
            "confidence": round(self.confidence, 3),
            "last_decision": f"{emergency_text} — {len(self.last_assessment.get('activated_systems', []))} systems active" if self.last_assessment else "Awaiting first analysis",
            "last_decision_time": self.last_decision_time.isoformat() if self.last_decision_time else None,
            "processing_time_ms": self.processing_time_ms,
            "health": self.health,
            "recommendation": f"Emergency protocols {'ACTIVE' if self.emergency_active else 'on standby'}. {len(self.incident_log)} incidents auto-generated.",
            "metrics": {
                "assessments_completed": self.assessment_count,
                "emergency_active": self.emergency_active,
                "incidents_generated": len(self.incident_log),
                "systems_active": len(self.last_assessment.get("activated_systems", [])) if self.last_assessment else 0,
            }
        }


# Singleton
emergency_response_agent = EmergencyResponseAgent()
