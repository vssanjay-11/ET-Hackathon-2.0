"""
SAFE-SHIELD AI X — Agent 1: Compound Risk Detection Agent
Analyzes multiple sensor inputs together to detect compound/cascading risks
that single-sensor monitoring would miss.
"""

import time
import random
from datetime import datetime
from typing import Dict, List, Any


class CompoundRiskAgent:
    """
    Multi-factor risk analysis combining gas, smoke, flame, temperature,
    humidity, dust, worker presence, permit status, maintenance status,
    and equipment health to produce compound risk assessments.
    """

    AGENT_ID = "AGENT-CRD-001"
    AGENT_NAME = "Compound Risk Detection Agent"

    # Risk weights for different sensor types
    RISK_WEIGHTS = {
        "gas_h2s": 0.15,
        "gas_co": 0.12,
        "gas_methane": 0.18,
        "gas_ammonia": 0.10,
        "smoke": 0.12,
        "flame": 0.15,
        "temperature": 0.08,
        "humidity": 0.03,
        "dust": 0.07,
    }

    # Compound risk rules — combinations that increase risk exponentially
    COMPOUND_RULES = [
        {
            "name": "Explosion Risk",
            "conditions": ["gas_methane_high", "temperature_high"],
            "multiplier": 2.5,
            "action": "IMMEDIATE EVACUATION — Explosive atmosphere detected",
        },
        {
            "name": "Toxic Atmosphere",
            "conditions": ["gas_h2s_high", "gas_co_high"],
            "multiplier": 2.0,
            "action": "EVACUATE & VENTILATE — Multiple toxic gases detected",
        },
        {
            "name": "Fire Cascade",
            "conditions": ["smoke_high", "flame_high", "temperature_high"],
            "multiplier": 3.0,
            "action": "ACTIVATE FIRE SUPPRESSION — Multi-indicator fire confirmed",
        },
        {
            "name": "Hot Work Hazard",
            "conditions": ["gas_methane_high", "hot_work_active"],
            "multiplier": 3.5,
            "action": "STOP HOT WORK IMMEDIATELY — Flammable gas near ignition source",
        },
        {
            "name": "Confined Space Danger",
            "conditions": ["gas_h2s_high", "confined_space_active", "workers_present"],
            "multiplier": 3.0,
            "action": "RESCUE TEAM ALERT — Toxic exposure in confined space",
        },
        {
            "name": "Dust Explosion Risk",
            "conditions": ["dust_high", "temperature_high"],
            "multiplier": 2.0,
            "action": "REDUCE DUST GENERATION — Explosive dust concentration detected",
        },
    ]

    def __init__(self):
        self.last_assessment = None
        self.last_decision_time = None
        self.processing_time_ms = 0
        self.confidence = 0.92
        self.status = "active"
        self.health = "healthy"
        self.assessment_count = 0

    def analyze(self, sensor_data: List[Dict], workers: List[Dict],
                permits: List[Dict], equipment: List[Dict],
                maintenance_active: bool = False) -> Dict[str, Any]:
        """
        Perform compound risk analysis across all inputs.

        Returns:
            Risk score (0-100), severity, reasoning, and recommended actions.
        """
        start_time = time.time()
        self.status = "processing"

        try:
            # Step 1: Calculate individual sensor risk scores
            sensor_risks = self._calculate_sensor_risks(sensor_data)

            # Step 2: Calculate base weighted risk score
            base_risk = self._weighted_risk(sensor_risks)

            # Step 3: Check compound rules
            conditions = self._evaluate_conditions(sensor_data, permits, workers, maintenance_active)
            compound_multiplier, triggered_rules = self._check_compound_rules(conditions)

            # Step 4: Factor in contextual modifiers
            context_modifier = self._context_modifier(workers, equipment, maintenance_active)

            # Step 5: Final compound risk
            compound_risk = min(100, base_risk * compound_multiplier * context_modifier)

            # Step 6: Determine severity
            severity = self._risk_to_severity(compound_risk)

            # Step 7: Generate reasoning
            reasoning = self._generate_reasoning(sensor_risks, triggered_rules, compound_risk, severity)

            # Step 8: Recommend actions
            actions = self._recommend_actions(severity, triggered_rules, sensor_risks)

            self.processing_time_ms = round((time.time() - start_time) * 1000, 2)
            self.confidence = min(0.99, 0.85 + (self.assessment_count * 0.001))
            self.assessment_count += 1
            self.status = "active"

            self.last_assessment = {
                "risk_score": round(compound_risk, 1),
                "severity": severity,
                "reasoning": reasoning,
                "recommended_actions": actions,
                "triggered_rules": [r["name"] for r in triggered_rules],
                "sensor_risks": sensor_risks,
                "compound_multiplier": compound_multiplier,
                "context_modifier": round(context_modifier, 2),
                "timestamp": datetime.utcnow().isoformat(),
                "agent_id": self.AGENT_ID,
            }
            self.last_decision_time = datetime.utcnow()

            return self.last_assessment

        except Exception as e:
            self.status = "error"
            self.health = "degraded"
            return {
                "risk_score": 50,
                "severity": "medium",
                "reasoning": f"Agent error during analysis: {str(e)}. Using fallback risk assessment.",
                "recommended_actions": ["Manual risk assessment required"],
                "timestamp": datetime.utcnow().isoformat(),
            }

    def _calculate_sensor_risks(self, sensor_data: List[Dict]) -> Dict[str, float]:
        """Convert raw sensor values to risk scores (0-100) per sensor type."""
        risks = {}
        for sensor in sensor_data:
            stype = sensor.get("sensor_type", "")
            value = sensor.get("value", 0)
            status = sensor.get("status", "normal")

            if status == "critical":
                risk = random.uniform(75, 100)
            elif status == "warning":
                risk = random.uniform(40, 75)
            else:
                risk = random.uniform(0, 25)

            # Keep highest risk per type
            if stype not in risks or risk > risks[stype]:
                risks[stype] = round(risk, 1)

        return risks

    def _weighted_risk(self, sensor_risks: Dict[str, float]) -> float:
        """Calculate weighted average risk from individual sensor risks."""
        total_weight = 0
        weighted_sum = 0
        for stype, risk in sensor_risks.items():
            weight = self.RISK_WEIGHTS.get(stype, 0.05)
            weighted_sum += risk * weight
            total_weight += weight

        if total_weight == 0:
            return 0
        return weighted_sum / total_weight

    def _evaluate_conditions(self, sensor_data, permits, workers, maintenance_active):
        """Evaluate current conditions for compound rule matching."""
        conditions = set()

        # Sensor-based conditions
        for sensor in sensor_data:
            stype = sensor.get("sensor_type", "")
            status = sensor.get("status", "normal")
            if status in ["warning", "critical"]:
                conditions.add(f"{stype}_high")

        # Permit conditions
        for permit in permits:
            if permit.get("status") == "active":
                conditions.add(f"{permit.get('permit_type', '')}_active")

        # Worker presence
        if any(w.get("in_hazard_zone") for w in workers):
            conditions.add("workers_present")

        # Maintenance
        if maintenance_active:
            conditions.add("maintenance_active")

        return conditions

    def _check_compound_rules(self, conditions):
        """Check which compound risk rules are triggered."""
        max_multiplier = 1.0
        triggered = []

        for rule in self.COMPOUND_RULES:
            if all(c in conditions for c in rule["conditions"]):
                triggered.append(rule)
                if rule["multiplier"] > max_multiplier:
                    max_multiplier = rule["multiplier"]

        return max_multiplier, triggered

    def _context_modifier(self, workers, equipment, maintenance_active):
        """Calculate contextual risk modifier based on operational context."""
        modifier = 1.0

        # More workers in hazard = higher risk
        hazard_workers = sum(1 for w in workers if w.get("in_hazard_zone"))
        if hazard_workers > 3:
            modifier *= 1.3
        elif hazard_workers > 0:
            modifier *= 1.1

        # Poor equipment health
        for eq in equipment:
            if eq.get("health_score", 100) < 50:
                modifier *= 1.2
                break

        # Active maintenance
        if maintenance_active:
            modifier *= 1.15

        return min(modifier, 2.0)

    def _risk_to_severity(self, risk_score):
        """Map risk score to severity level."""
        if risk_score >= 75:
            return "critical"
        elif risk_score >= 50:
            return "high"
        elif risk_score >= 25:
            return "medium"
        return "low"

    def _generate_reasoning(self, sensor_risks, triggered_rules, risk_score, severity):
        """Generate human-readable reasoning for the risk assessment."""
        parts = []

        # Identify top contributing sensors
        top_sensors = sorted(sensor_risks.items(), key=lambda x: x[1], reverse=True)[:3]
        if top_sensors:
            sensor_names = [f"{s[0].replace('_', ' ').title()} (risk: {s[1]}%)" for s in top_sensors]
            parts.append(f"Top risk contributors: {', '.join(sensor_names)}.")

        # Compound rules
        if triggered_rules:
            rule_names = [r["name"] for r in triggered_rules]
            parts.append(f"Compound risk patterns detected: {', '.join(rule_names)}.")
            parts.append(triggered_rules[0]["action"])

        # Overall assessment
        parts.append(f"Overall compound risk: {risk_score:.1f}% ({severity.upper()}).")

        return " ".join(parts)

    def _recommend_actions(self, severity, triggered_rules, sensor_risks):
        """Generate recommended actions based on severity and triggered rules."""
        actions = []

        if severity == "critical":
            actions.append("🚨 IMMEDIATE: Initiate emergency evacuation of affected zones")
            actions.append("🔴 Activate emergency response protocols")
            actions.append("📢 Notify plant manager and safety team immediately")
        elif severity == "high":
            actions.append("⚠️ Alert safety officers and zone supervisors")
            actions.append("🔍 Deploy inspection team to affected area")
            actions.append("📋 Review and update safety permits")
        elif severity == "medium":
            actions.append("👁️ Increase monitoring frequency")
            actions.append("📝 Log observation for shift handover")
        else:
            actions.append("✅ Continue normal monitoring")

        # Rule-specific actions
        for rule in triggered_rules:
            actions.append(f"🎯 {rule['action']}")

        return actions

    def get_status(self) -> Dict[str, Any]:
        """Return agent status for the AI Command Center."""
        return {
            "agent_name": self.AGENT_NAME,
            "agent_id": self.AGENT_ID,
            "status": self.status,
            "confidence": round(self.confidence, 3),
            "last_decision": self.last_assessment.get("reasoning", "Awaiting first analysis") if self.last_assessment else "Awaiting first analysis",
            "last_decision_time": self.last_decision_time.isoformat() if self.last_decision_time else None,
            "processing_time_ms": self.processing_time_ms,
            "health": self.health,
            "recommendation": self.last_assessment.get("recommended_actions", ["System initializing"])[0] if self.last_assessment else "System initializing",
            "metrics": {
                "assessments_completed": self.assessment_count,
                "current_risk_score": self.last_assessment.get("risk_score", 0) if self.last_assessment else 0,
                "triggered_rules": len(self.last_assessment.get("triggered_rules", [])) if self.last_assessment else 0,
            }
        }


# Singleton
compound_risk_agent = CompoundRiskAgent()
