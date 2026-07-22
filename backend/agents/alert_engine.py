"""
SAFE-SHIELD AI X — Alert Engine
Generates realistic industrial safety alerts based on sensor data and AI agent outputs.
"""

import random
from datetime import datetime
from typing import Dict, List, Any


class AlertEngine:
    """
    Monitors sensor data and AI outputs to generate appropriate alerts.
    Each alert includes type, severity, description, and AI recommendation.
    """

    # Alert templates with severity and recommendations
    ALERT_TEMPLATES = {
        "gas_leak": {
            "titles": [
                "Gas Leak Detected — {zone}",
                "Elevated Gas Concentration in {zone}",
                "H₂S Level Above Safe Limit — {zone}",
            ],
            "severity": "critical",
            "recommendations": [
                "Evacuate affected area immediately. Activate ventilation systems.",
                "Isolate gas source. Deploy gas detection team.",
                "Initiate emergency shutdown of affected process unit.",
            ],
        },
        "smoke_detected": {
            "titles": [
                "Smoke Detected in {zone}",
                "Smoke Sensor Triggered — {zone}",
            ],
            "severity": "high",
            "recommendations": [
                "Investigate source immediately. Prepare fire suppression.",
                "Dispatch fire safety team. Check for smoldering equipment.",
            ],
        },
        "fire_detected": {
            "titles": [
                "🔥 Fire Alarm Activated — {zone}",
                "Flame Sensor Triggered — {zone}",
            ],
            "severity": "critical",
            "recommendations": [
                "EVACUATE immediately. Activate fire suppression systems.",
                "Call fire brigade. Initiate emergency response protocol.",
            ],
        },
        "high_temperature": {
            "titles": [
                "High Temperature Alert — {zone}",
                "Temperature Exceeds Safe Limit in {zone}",
            ],
            "severity": "high",
            "recommendations": [
                "Check cooling systems. Reduce process load.",
                "Inspect heat sources. Verify HVAC operation.",
            ],
        },
        "unauthorized_worker": {
            "titles": [
                "Unauthorized Worker Entry — {zone}",
                "Restricted Zone Breach — {zone}",
            ],
            "severity": "high",
            "recommendations": [
                "Security alert: verify worker credentials and valid permit.",
                "Contact zone supervisor. Check work permit status.",
            ],
        },
        "machine_failure": {
            "titles": [
                "Equipment Failure Alert — {equipment}",
                "Machine Malfunction Detected — {equipment}",
            ],
            "severity": "high",
            "recommendations": [
                "Initiate emergency shutdown. Dispatch maintenance team.",
                "Isolate equipment. Check for secondary damage.",
            ],
        },
        "sensor_failure": {
            "titles": [
                "Sensor Offline — {sensor_id} in {zone}",
                "Communication Lost with Sensor {sensor_id}",
            ],
            "severity": "medium",
            "recommendations": [
                "Check sensor power and connectivity. Deploy backup monitoring.",
                "Inspect sensor and replace battery if needed.",
            ],
        },
        "emergency_button": {
            "titles": [
                "🚨 Emergency Button Pressed — {zone}",
                "Manual Emergency Alert — {zone}",
            ],
            "severity": "critical",
            "recommendations": [
                "Respond immediately. Dispatch emergency team to {zone}.",
                "Initiate emergency protocol. Account for all personnel.",
            ],
        },
        "maintenance_due": {
            "titles": [
                "Maintenance Overdue — {equipment}",
                "Scheduled Maintenance Due — {equipment}",
            ],
            "severity": "medium",
            "recommendations": [
                "Schedule maintenance immediately to prevent failure.",
                "Contact maintenance team. Prepare replacement parts.",
            ],
        },
        "power_failure": {
            "titles": [
                "Power Supply Failure — {zone}",
                "Backup Power Activated — {zone}",
            ],
            "severity": "high",
            "recommendations": [
                "Switch to backup power. Check generator status.",
                "Verify UPS systems. Contact electrical team.",
            ],
        },
        "ppe_violation": {
            "titles": [
                "PPE Violation Detected — Worker {worker}",
                "Safety Gear Non-Compliance — {zone}",
            ],
            "severity": "medium",
            "recommendations": [
                "Notify worker supervisor. Enforce PPE compliance.",
                "Provide replacement PPE. Document violation.",
            ],
        },
        "high_noise": {
            "titles": [
                "Noise Level Exceeds Limit — {zone}",
            ],
            "severity": "medium",
            "recommendations": [
                "Provide hearing protection. Investigate noise source.",
            ],
        },
    }

    def __init__(self):
        self.alert_counter = 0
        self.recent_alerts: List[Dict] = []
        self.max_recent = 50

    def process(self, sensor_data: Dict, decision: Dict = None) -> List[Dict]:
        """
        Generate alerts based on current sensor state and AI decisions.
        Returns list of new alerts generated this cycle.
        """
        new_alerts = []
        sensors = sensor_data.get("sensors", [])
        anomalies = sensor_data.get("anomalies", [])
        binary = sensor_data.get("binary_sensors", {})

        # Check sensor anomalies
        for anomaly in anomalies:
            alert_type = self._map_sensor_to_alert(anomaly["sensor_type"])
            if alert_type and random.random() < 0.3:  # Don't flood with alerts
                alert = self._create_alert(
                    alert_type=alert_type,
                    zone=anomaly["zone"],
                    sensor_id=anomaly["sensor_id"],
                    value=anomaly["value"],
                )
                new_alerts.append(alert)

        # Check emergency buttons
        for zone, pressed in binary.get("emergency_buttons", {}).items():
            if pressed:
                alert = self._create_alert("emergency_button", zone=zone)
                new_alerts.append(alert)

        # Check power failures
        for zone, status in binary.get("power_status", {}).items():
            if status == "failure":
                alert = self._create_alert("power_failure", zone=zone)
                new_alerts.append(alert)

        # Check sensor offline
        for sensor in sensors:
            if sensor.get("status") == "offline" and random.random() < 0.5:
                alert = self._create_alert(
                    "sensor_failure",
                    zone=sensor.get("zone"),
                    sensor_id=sensor.get("sensor_id"),
                )
                new_alerts.append(alert)

        # Random supplementary alerts (~2% chance)
        if random.random() < 0.02:
            alert_type = random.choice(["maintenance_due", "ppe_violation", "high_noise"])
            zone = random.choice(["Zone-A", "Zone-B", "Zone-C", "Zone-D", "Zone-E"])
            alert = self._create_alert(alert_type, zone=zone)
            new_alerts.append(alert)

        # Store recent alerts
        self.recent_alerts = (new_alerts + self.recent_alerts)[:self.max_recent]

        return new_alerts

    def _map_sensor_to_alert(self, sensor_type: str) -> str:
        """Map sensor type to alert type."""
        mapping = {
            "gas_h2s": "gas_leak",
            "gas_co": "gas_leak",
            "gas_methane": "gas_leak",
            "gas_ammonia": "gas_leak",
            "smoke": "smoke_detected",
            "flame": "fire_detected",
            "temperature": "high_temperature",
            "motor_temp": "machine_failure",
        }
        return mapping.get(sensor_type)

    def _create_alert(self, alert_type: str, zone: str = "Unknown",
                      sensor_id: str = None, value: float = None,
                      equipment: str = None, worker: str = None) -> Dict:
        """Create a formatted alert dictionary."""
        self.alert_counter += 1
        template = self.ALERT_TEMPLATES.get(alert_type, {})

        titles = template.get("titles", [f"Alert in {zone}"])
        title = random.choice(titles).format(
            zone=zone, sensor_id=sensor_id or "N/A",
            equipment=equipment or "Unknown", worker=worker or "Unknown"
        )

        recommendations = template.get("recommendations", ["Investigate immediately."])
        recommendation = random.choice(recommendations).format(zone=zone)

        description = title
        if value is not None:
            description += f" — Sensor reading: {value:.2f}"

        return {
            "id": self.alert_counter,
            "timestamp": datetime.utcnow().isoformat(),
            "alert_type": alert_type,
            "severity": template.get("severity", "medium"),
            "title": title,
            "description": description,
            "zone": zone,
            "sensor_id": sensor_id,
            "is_acknowledged": False,
            "ai_recommendation": recommendation,
            "risk_score": random.uniform(40, 95) if template.get("severity") in ["critical", "high"] else random.uniform(15, 50),
        }

    def get_summary(self) -> Dict:
        """Get alert summary statistics."""
        alerts = self.recent_alerts
        return {
            "total": len(alerts),
            "critical": len([a for a in alerts if a["severity"] == "critical"]),
            "high": len([a for a in alerts if a["severity"] == "high"]),
            "medium": len([a for a in alerts if a["severity"] == "medium"]),
            "low": len([a for a in alerts if a["severity"] == "low"]),
            "unacknowledged": len([a for a in alerts if not a["is_acknowledged"]]),
            "recent_alerts": alerts[:20],
        }


# Singleton
alert_engine = AlertEngine()
