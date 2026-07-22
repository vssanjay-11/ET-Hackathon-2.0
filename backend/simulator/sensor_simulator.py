"""
SAFE-SHIELD AI X — Industrial Sensor Simulator
Generates realistic sensor data with random anomalies for 16+ sensor types.
Designed to mimic real industrial IoT sensor behavior.
"""

import random
import math
import time
from datetime import datetime
from typing import Dict, List, Any


class SensorSimulator:
    """
    Simulates industrial IoT sensors with realistic drift, noise, and anomalies.
    Generates new values every call cycle. Anomalies occur randomly (~5% chance).
    """

    # Sensor configuration: (min_normal, max_normal, unit, critical_threshold)
    SENSOR_CONFIGS = {
        "gas_h2s": {"min": 0, "max": 10, "unit": "ppm", "critical": 20, "warning": 10},
        "gas_co": {"min": 0, "max": 25, "unit": "ppm", "critical": 50, "warning": 25},
        "gas_methane": {"min": 0, "max": 1.0, "unit": "%LEL", "critical": 2.5, "warning": 1.0},
        "gas_ammonia": {"min": 0, "max": 15, "unit": "ppm", "critical": 35, "warning": 25},
        "smoke": {"min": 0, "max": 0.1, "unit": "obs/m", "critical": 0.3, "warning": 0.15},
        "temperature": {"min": 20, "max": 45, "unit": "°C", "critical": 60, "warning": 50},
        "humidity": {"min": 30, "max": 70, "unit": "%RH", "critical": 95, "warning": 85},
        "dust": {"min": 0, "max": 100, "unit": "µg/m³", "critical": 300, "warning": 200},
        "flame": {"min": 0, "max": 0, "unit": "IR", "critical": 1, "warning": 0.5},
        "noise": {"min": 60, "max": 85, "unit": "dB", "critical": 105, "warning": 90},
        "vibration": {"min": 0.1, "max": 2.5, "unit": "mm/s", "critical": 7.0, "warning": 4.5},
        "motor_temp": {"min": 40, "max": 75, "unit": "°C", "critical": 100, "warning": 85},
        "motor_current": {"min": 15, "max": 40, "unit": "A", "critical": 60, "warning": 50},
    }

    # Zone definitions for the plant
    ZONES = ["Zone-A", "Zone-B", "Zone-C", "Zone-D", "Zone-E", "Zone-F", "Zone-G"]

    def __init__(self):
        self.tick = 0
        self.anomaly_active = False
        self.anomaly_zone = None
        self.anomaly_start = 0
        self.anomaly_duration = 0

        # Initialize sensor state with baseline values
        self.sensors: Dict[str, Dict[str, Any]] = {}
        self._initialize_sensors()

        # Binary/discrete sensors
        self.door_status = {z: "closed" for z in self.ZONES}
        self.emergency_buttons = {z: False for z in self.ZONES}
        self.power_status = {z: "normal" for z in self.ZONES}
        self.network_status = {z: "online" for z in self.ZONES}
        self.worker_rfid = {}

    def _initialize_sensors(self):
        """Create all sensor instances across zones."""
        sensor_id = 1
        for zone in self.ZONES:
            for sensor_type, config in self.SENSOR_CONFIGS.items():
                sid = f"SEN-{sensor_id:03d}"
                mid = (config["min"] + config["max"]) / 2
                self.sensors[sid] = {
                    "sensor_id": sid,
                    "sensor_type": sensor_type,
                    "zone": zone,
                    "value": mid + random.uniform(-mid * 0.1, mid * 0.1),
                    "unit": config["unit"],
                    "status": "normal",
                    "battery_level": random.uniform(70, 100),
                    "is_anomaly": False,
                    "config": config,
                    "base_value": mid,
                }
                sensor_id += 1

    def update(self) -> Dict[str, Any]:
        """
        Generate one tick of sensor data. Called every second.
        Returns complete sensor state + any triggered anomalies.
        """
        self.tick += 1
        anomalies_triggered = []

        # Random anomaly trigger (~3% chance per tick, max every 30 ticks)
        if not self.anomaly_active and self.tick % 30 == 0 and random.random() < 0.15:
            self.anomaly_active = True
            self.anomaly_zone = random.choice(self.ZONES)
            self.anomaly_start = self.tick
            self.anomaly_duration = random.randint(15, 45)  # 15-45 seconds

        # End anomaly
        if self.anomaly_active and (self.tick - self.anomaly_start) > self.anomaly_duration:
            self.anomaly_active = False
            self.anomaly_zone = None

        # Update each sensor
        for sid, sensor in self.sensors.items():
            config = sensor["config"]
            base = sensor["base_value"]

            # Time-varying sinusoidal drift (simulates temperature/pressure cycles)
            drift = math.sin(self.tick * 0.02 + hash(sid) % 100) * (config["max"] - config["min"]) * 0.15

            # Random noise
            noise = random.gauss(0, (config["max"] - config["min"]) * 0.05)

            # Normal value
            new_value = base + drift + noise

            # Anomaly injection in affected zone
            is_anomaly = False
            if self.anomaly_active and sensor["zone"] == self.anomaly_zone:
                anomaly_progress = (self.tick - self.anomaly_start) / self.anomaly_duration
                if sensor["sensor_type"] in ["gas_h2s", "gas_co", "gas_methane", "gas_ammonia", "smoke", "flame"]:
                    # Spike hazardous sensors
                    spike = config["critical"] * (0.5 + anomaly_progress * 0.8)
                    new_value = base + spike + noise
                    is_anomaly = True
                elif sensor["sensor_type"] in ["temperature", "motor_temp"]:
                    new_value = base + (config["warning"] - base) * anomaly_progress + noise
                    is_anomaly = True

            # Clamp to physical bounds
            new_value = max(0, new_value)

            # Determine status
            if new_value >= config["critical"]:
                status = "critical"
            elif new_value >= config["warning"]:
                status = "warning"
            else:
                status = "normal"

            # Battery drain simulation
            battery = sensor["battery_level"] - random.uniform(0, 0.005)
            if battery < 0:
                battery = random.uniform(80, 100)  # Simulated recharge

            # Random sensor offline (~0.1% chance)
            if random.random() < 0.001:
                status = "offline"
                new_value = 0

            sensor["value"] = round(new_value, 3)
            sensor["status"] = status
            sensor["battery_level"] = round(battery, 1)
            sensor["is_anomaly"] = is_anomaly

            if is_anomaly:
                anomalies_triggered.append({
                    "sensor_id": sid,
                    "sensor_type": sensor["sensor_type"],
                    "zone": sensor["zone"],
                    "value": sensor["value"],
                    "status": status,
                })

        # Update binary sensors randomly
        for zone in self.ZONES:
            if random.random() < 0.002:
                self.door_status[zone] = "open" if self.door_status[zone] == "closed" else "closed"
            if random.random() < 0.001:
                self.emergency_buttons[zone] = True
            else:
                self.emergency_buttons[zone] = False
            if random.random() < 0.001:
                self.power_status[zone] = random.choice(["normal", "backup", "failure"])
            if random.random() < 0.0005:
                self.network_status[zone] = random.choice(["online", "degraded", "offline"])

        return {
            "tick": self.tick,
            "timestamp": datetime.utcnow().isoformat(),
            "sensors": self._get_sensor_list(),
            "anomalies": anomalies_triggered,
            "anomaly_active": self.anomaly_active,
            "anomaly_zone": self.anomaly_zone,
            "binary_sensors": {
                "door_status": self.door_status,
                "emergency_buttons": self.emergency_buttons,
                "power_status": self.power_status,
                "network_status": self.network_status,
            }
        }

    def _get_sensor_list(self) -> List[Dict[str, Any]]:
        """Return sensor data without internal config."""
        return [
            {
                "sensor_id": s["sensor_id"],
                "sensor_type": s["sensor_type"],
                "zone": s["zone"],
                "value": s["value"],
                "unit": s["unit"],
                "status": s["status"],
                "battery_level": s["battery_level"],
                "is_anomaly": s["is_anomaly"],
            }
            for s in self.sensors.values()
        ]

    def get_sensor_by_zone(self, zone: str) -> List[Dict[str, Any]]:
        """Get all sensors for a specific zone."""
        return [
            s for s in self._get_sensor_list() if s["zone"] == zone
        ]

    def get_sensor_by_type(self, sensor_type: str) -> List[Dict[str, Any]]:
        """Get all sensors of a specific type."""
        return [
            s for s in self._get_sensor_list() if s["sensor_type"] == sensor_type
        ]

    def get_summary(self) -> Dict[str, Any]:
        """Return aggregated sensor summary."""
        sensors = self._get_sensor_list()
        return {
            "total_sensors": len(sensors),
            "online": sum(1 for s in sensors if s["status"] != "offline"),
            "offline": sum(1 for s in sensors if s["status"] == "offline"),
            "warning": sum(1 for s in sensors if s["status"] == "warning"),
            "critical": sum(1 for s in sensors if s["status"] == "critical"),
            "anomalies": sum(1 for s in sensors if s["is_anomaly"]),
        }


# Singleton instance
sensor_simulator = SensorSimulator()
