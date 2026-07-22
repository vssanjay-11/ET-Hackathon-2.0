"""
SAFE-SHIELD AI X — Central AI Decision Engine
Combines outputs from all 5 AI agents into a unified risk assessment
with human-readable explanations and action plans.
"""

import time
import random
from datetime import datetime
from typing import Dict, List, Any

from agents.compound_risk_agent import compound_risk_agent
from agents.worker_safety_agent import worker_safety_agent
from agents.predictive_maintenance_agent import predictive_maintenance_agent
from agents.emergency_response_agent import emergency_response_agent
from agents.compliance_agent import compliance_agent


class DecisionEngine:
    """
    Central AI brain that orchestrates all agents, aggregates their outputs,
    and produces a unified risk assessment with explainable reasoning.
    """

    # Agent contribution weights to overall risk
    AGENT_WEIGHTS = {
        "compound_risk": 0.35,
        "worker_safety": 0.25,
        "predictive_maintenance": 0.15,
        "emergency_response": 0.10,
        "compliance": 0.15,
    }

    def __init__(self):
        self.last_assessment = None
        self.last_update = None
        self.cycle_count = 0

    def process_cycle(self, sensor_data: List[Dict], workers: List[Dict],
                      equipment: List[Dict], permits: List[Dict],
                      compliance_records: List[Dict] = None,
                      maintenance_active: bool = False) -> Dict[str, Any]:
        """
        Run a complete decision cycle across all agents.
        This is called every second by the background simulation loop.
        """
        start_time = time.time()
        self.cycle_count += 1

        # ─── Run All Agents ────────────────────────────────────────────

        # Agent 1: Compound Risk
        risk_result = compound_risk_agent.analyze(
            sensor_data=sensor_data,
            workers=workers,
            permits=permits,
            equipment=equipment,
            maintenance_active=maintenance_active,
        )

        # Agent 2: Worker Safety
        worker_result = worker_safety_agent.analyze(
            workers=workers,
            sensor_data=sensor_data,
        )

        # Agent 3: Predictive Maintenance
        maintenance_result = predictive_maintenance_agent.analyze(
            equipment_list=equipment,
            sensor_data=sensor_data,
        )

        # Agent 4: Emergency Response (based on risk assessment)
        emergency_result = emergency_response_agent.analyze(
            risk_assessment={
                "risk_level": risk_result.get("severity", "low"),
                "risk_score": risk_result.get("risk_score", 0),
                "reasoning": risk_result.get("reasoning", ""),
            },
            sensor_data=sensor_data,
            workers=workers,
        )

        # Agent 5: Compliance
        compliance_result = compliance_agent.analyze(
            compliance_records=compliance_records,
        )

        # ─── Aggregate Risk Scores ─────────────────────────────────────

        agent_scores = {
            "compound_risk": risk_result.get("risk_score", 0),
            "worker_safety": worker_result.get("average_risk", 0),
            "predictive_maintenance": (100 - maintenance_result.get("average_health", 100)),
            "emergency_response": 80 if emergency_result.get("emergency_active") else 10,
            "compliance": (100 - compliance_result.get("overall_compliance", 100)),
        }

        # Weighted overall risk
        overall_risk = sum(
            score * self.AGENT_WEIGHTS[agent]
            for agent, score in agent_scores.items()
        )
        overall_risk = min(100, max(0, overall_risk))

        # Risk level
        risk_level = self._risk_level(overall_risk)

        # ─── Generate Unified Reasoning ────────────────────────────────

        reasoning = self._generate_reasoning(
            overall_risk, risk_level, risk_result, worker_result,
            maintenance_result, emergency_result, compliance_result
        )

        # Action plan
        action_plan = self._generate_action_plan(
            risk_level, risk_result, worker_result,
            maintenance_result, compliance_result
        )

        # Risk categories breakdown
        risk_categories = {
            "Environmental Hazard": round(agent_scores["compound_risk"], 1),
            "Worker Safety": round(agent_scores["worker_safety"], 1),
            "Equipment Reliability": round(agent_scores["predictive_maintenance"], 1),
            "Emergency Status": round(agent_scores["emergency_response"], 1),
            "Regulatory Compliance": round(agent_scores["compliance"], 1),
        }

        total_time = round((time.time() - start_time) * 1000, 2)

        self.last_assessment = {
            "overall_risk_score": round(overall_risk, 1),
            "risk_level": risk_level,
            "reasoning": reasoning,
            "action_plan": action_plan,
            "risk_categories": risk_categories,
            "agent_scores": {k: round(v, 1) for k, v in agent_scores.items()},
            "agent_results": {
                "compound_risk": risk_result,
                "worker_safety": worker_result,
                "predictive_maintenance": maintenance_result,
                "emergency_response": emergency_result,
                "compliance": compliance_result,
            },
            "processing_time_ms": total_time,
            "cycle_count": self.cycle_count,
            "timestamp": datetime.utcnow().isoformat(),
        }
        self.last_update = datetime.utcnow()

        return self.last_assessment

    def _risk_level(self, score):
        if score >= 75: return "critical"
        if score >= 50: return "high"
        if score >= 25: return "medium"
        return "low"

    def _generate_reasoning(self, overall_risk, risk_level, risk, worker, maintenance, emergency, compliance):
        """Generate comprehensive human-readable reasoning."""
        parts = []

        # Overall summary
        parts.append(f"Overall plant risk assessed at {overall_risk:.1f}% ({risk_level.upper()}).")

        # Compound risk insights
        if risk.get("risk_score", 0) > 50:
            triggered = risk.get("triggered_rules", [])
            if triggered:
                parts.append(f"Compound risk patterns active: {', '.join(triggered)}.")
            parts.append(f"Environmental hazard risk at {risk['risk_score']:.1f}%.")

        # Worker safety
        hr_workers = worker.get("high_risk_workers", 0)
        in_hazard = worker.get("in_hazard_zone", 0)
        if hr_workers > 0:
            parts.append(f"{hr_workers} worker(s) in high-risk condition.")
        if in_hazard > 0:
            parts.append(f"{in_hazard} worker(s) operating inside hazard zones.")

        # Maintenance
        critical_eq = maintenance.get("critical", 0)
        if critical_eq > 0:
            parts.append(f"{critical_eq} equipment item(s) in critical condition — failure imminent.")
        predictions = maintenance.get("failure_predictions", [])
        if predictions:
            parts.append(f"{len(predictions)} failure prediction(s) flagged by predictive maintenance.")

        # Emergency
        if emergency.get("emergency_active"):
            parts.append(f"🚨 EMERGENCY PROTOCOLS ACTIVE — {len(emergency.get('activated_systems', []))} systems engaged.")

        # Compliance
        comp_pct = compliance.get("overall_compliance", 100)
        if comp_pct < 80:
            parts.append(f"⚠️ Regulatory compliance at {comp_pct:.1f}% — below acceptable threshold.")
            violations = compliance.get("total_violations", 0)
            if violations:
                parts.append(f"{violations} active compliance violation(s).")

        return " ".join(parts)

    def _generate_action_plan(self, risk_level, risk, worker, maintenance, compliance):
        """Generate prioritized action plan."""
        actions = []

        if risk_level == "critical":
            actions.append("🚨 PRIORITY 1: Execute emergency evacuation and response protocols")
            actions.append("📢 PRIORITY 2: Notify plant management and emergency services")
        elif risk_level == "high":
            actions.append("⚠️ PRIORITY 1: Dispatch safety team to affected zones")
            actions.append("🔍 PRIORITY 2: Investigate and contain identified hazards")

        # Worker-specific actions
        if worker.get("ppe_non_compliant", 0) > 0:
            actions.append(f"👷 Address {worker['ppe_non_compliant']} PPE non-compliance issue(s)")
        if worker.get("high_fatigue", 0) > 0:
            actions.append(f"😴 Rotate {worker['high_fatigue']} fatigued worker(s) for mandatory rest")

        # Maintenance actions
        for pred in maintenance.get("failure_predictions", [])[:2]:
            actions.append(f"🔧 Schedule urgent maintenance for {pred['equipment_name']} (failure probability: {pred['failure_probability']*100:.0f}%)")

        # Compliance actions
        if compliance.get("total_violations", 0) > 0:
            actions.append(f"📋 Resolve {compliance['total_violations']} compliance violation(s) before next inspection")

        if not actions:
            actions.append("✅ Continue normal operations and monitoring")

        return actions

    def get_all_agent_statuses(self) -> List[Dict]:
        """Return status of all AI agents for the Command Center."""
        return [
            compound_risk_agent.get_status(),
            worker_safety_agent.get_status(),
            predictive_maintenance_agent.get_status(),
            emergency_response_agent.get_status(),
            compliance_agent.get_status(),
        ]


# Singleton
decision_engine = DecisionEngine()
