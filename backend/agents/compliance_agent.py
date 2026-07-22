"""
SAFE-SHIELD AI X — Agent 5: Compliance Intelligence Agent
Monitors regulatory compliance across Factory Act, PESO, DGMS,
Fire Safety, and other Indian industrial regulations.
"""

import time
import random
from datetime import datetime, timedelta
from typing import Dict, List, Any


class ComplianceAgent:
    """
    Continuously monitors regulatory compliance status, identifies violations,
    tracks inspection schedules, and generates recommendations.
    """

    AGENT_ID = "AGENT-CIA-005"
    AGENT_NAME = "Compliance Intelligence Agent"

    # Regulatory frameworks monitored
    REGULATIONS = {
        "Factories Act 1948": {
            "categories": ["General Safety", "Worker Welfare", "Working Hours", "Hazardous Processes"],
            "weight": 0.25,
        },
        "PESO": {
            "categories": ["Hazardous Material Storage", "Explosive Handling", "Transportation Safety", "Licensing"],
            "weight": 0.25,
        },
        "DGMS": {
            "categories": ["Mine Safety", "Ventilation Standards", "Emergency Preparedness", "Worker Training"],
            "weight": 0.20,
        },
        "Fire Safety Act": {
            "categories": ["Fire Prevention", "Emergency Preparedness", "Equipment Maintenance", "Training & Drills"],
            "weight": 0.20,
        },
        "Environment Protection Act": {
            "categories": ["Emission Control", "Waste Management", "Water Treatment"],
            "weight": 0.10,
        },
    }

    def __init__(self):
        self.last_assessment = None
        self.last_decision_time = None
        self.processing_time_ms = 0
        self.confidence = 0.91
        self.status = "active"
        self.health = "healthy"
        self.assessment_count = 0

        # Track compliance state
        self.compliance_state: Dict[str, Dict] = {}
        self._initialize_compliance()

    def _initialize_compliance(self):
        """Initialize compliance tracking state."""
        for reg, config in self.REGULATIONS.items():
            for cat in config["categories"]:
                key = f"{reg}|{cat}"
                self.compliance_state[key] = {
                    "regulation": reg,
                    "category": cat,
                    "compliance_percentage": random.uniform(70, 100),
                    "status": "compliant",
                    "last_inspection": datetime.utcnow() - timedelta(days=random.randint(10, 120)),
                    "next_inspection": datetime.utcnow() + timedelta(days=random.randint(15, 90)),
                    "pending_actions": random.randint(0, 3),
                }

    def analyze(self, compliance_records: List[Dict] = None,
                incidents: List[Dict] = None,
                maintenance_data: Dict = None) -> Dict[str, Any]:
        """Analyze compliance status across all regulations."""
        start_time = time.time()
        self.status = "processing"

        regulation_summaries = {}
        all_violations = []
        all_recommendations = []
        missing_documents = []
        pending_inspections = []

        overall_compliance = 0
        total_weight = 0

        for reg, config in self.REGULATIONS.items():
            reg_compliance = 0
            reg_items = 0
            reg_violations = []

            for cat in config["categories"]:
                key = f"{reg}|{cat}"
                state = self.compliance_state[key]

                # Simulate slight changes in compliance
                delta = random.uniform(-0.5, 0.3)
                state["compliance_percentage"] = max(40, min(100, state["compliance_percentage"] + delta))

                # Check for inspection deadlines
                days_until_inspection = (state["next_inspection"] - datetime.utcnow()).days
                if days_until_inspection < 0:
                    state["status"] = "expired"
                    reg_violations.append({
                        "regulation": reg,
                        "category": cat,
                        "violation": f"Overdue inspection for {cat} — {abs(days_until_inspection)} days past deadline",
                        "severity": "high",
                        "deadline": state["next_inspection"].isoformat(),
                    })
                elif days_until_inspection < 15:
                    pending_inspections.append({
                        "regulation": reg,
                        "category": cat,
                        "days_remaining": days_until_inspection,
                        "inspection_date": state["next_inspection"].isoformat(),
                    })

                # Low compliance = violation
                if state["compliance_percentage"] < 70:
                    state["status"] = "non_compliant"
                    reg_violations.append({
                        "regulation": reg,
                        "category": cat,
                        "violation": f"Compliance below threshold: {state['compliance_percentage']:.1f}%",
                        "severity": "medium" if state["compliance_percentage"] > 50 else "high",
                    })
                elif state["compliance_percentage"] < 85:
                    state["status"] = "pending"
                else:
                    state["status"] = "compliant"

                # Simulate missing documents (~5% chance)
                if random.random() < 0.05:
                    missing_documents.append({
                        "regulation": reg,
                        "category": cat,
                        "document": random.choice([
                            "Safety audit report",
                            "Training completion certificate",
                            "Equipment inspection certificate",
                            "Risk assessment document",
                            "Emergency drill record",
                            "Environmental clearance",
                        ]),
                    })

                reg_compliance += state["compliance_percentage"]
                reg_items += 1

            avg_compliance = reg_compliance / max(1, reg_items)
            overall_compliance += avg_compliance * config["weight"]
            total_weight += config["weight"]

            all_violations.extend(reg_violations)

            regulation_summaries[reg] = {
                "compliance_percentage": round(avg_compliance, 1),
                "status": "compliant" if avg_compliance >= 85 else "non_compliant" if avg_compliance < 70 else "pending",
                "categories": reg_items,
                "violations": len(reg_violations),
                "weight": config["weight"],
            }

        # Overall compliance
        overall = overall_compliance / max(0.01, total_weight)

        # Generate recommendations
        all_recommendations = self._generate_recommendations(regulation_summaries, all_violations, missing_documents)

        self.processing_time_ms = round((time.time() - start_time) * 1000, 2)
        self.assessment_count += 1
        self.confidence = min(0.97, 0.89 + self.assessment_count * 0.0005)
        self.status = "active"

        self.last_assessment = {
            "overall_compliance": round(overall, 1),
            "regulation_summaries": regulation_summaries,
            "total_regulations": len(self.REGULATIONS),
            "compliant": len([r for r in regulation_summaries.values() if r["status"] == "compliant"]),
            "non_compliant": len([r for r in regulation_summaries.values() if r["status"] == "non_compliant"]),
            "pending": len([r for r in regulation_summaries.values() if r["status"] == "pending"]),
            "total_violations": len(all_violations),
            "violations": all_violations[:10],  # Top 10
            "missing_documents": missing_documents[:5],
            "pending_inspections": pending_inspections,
            "recommendations": all_recommendations,
            "timestamp": datetime.utcnow().isoformat(),
            "agent_id": self.AGENT_ID,
        }
        self.last_decision_time = datetime.utcnow()

        return self.last_assessment

    def _generate_recommendations(self, summaries, violations, missing_docs):
        """Generate actionable compliance recommendations."""
        recs = []

        for reg, summary in summaries.items():
            if summary["compliance_percentage"] < 70:
                recs.append(f"🔴 URGENT: {reg} compliance at {summary['compliance_percentage']:.1f}% — immediate corrective action required")
            elif summary["compliance_percentage"] < 85:
                recs.append(f"🟡 ATTENTION: {reg} compliance at {summary['compliance_percentage']:.1f}% — schedule review and remediation")

        if missing_docs:
            recs.append(f"📄 {len(missing_docs)} document(s) missing — prepare and upload required documentation")

        if violations:
            recs.append(f"⚠️ {len(violations)} active violation(s) detected — assign responsible persons and set deadlines")

        if not recs:
            recs.append("✅ All regulations compliant — continue monitoring and prepare for upcoming inspections")

        return recs

    def get_status(self) -> Dict[str, Any]:
        """Return agent status for AI Command Center."""
        return {
            "agent_name": self.AGENT_NAME,
            "agent_id": self.AGENT_ID,
            "status": self.status,
            "confidence": round(self.confidence, 3),
            "last_decision": f"Overall compliance: {self.last_assessment.get('overall_compliance', 0):.1f}% — {self.last_assessment.get('total_violations', 0)} violations" if self.last_assessment else "Awaiting first analysis",
            "last_decision_time": self.last_decision_time.isoformat() if self.last_decision_time else None,
            "processing_time_ms": self.processing_time_ms,
            "health": self.health,
            "recommendation": self.last_assessment.get("recommendations", ["System initializing"])[0] if self.last_assessment else "System initializing",
            "metrics": {
                "assessments_completed": self.assessment_count,
                "overall_compliance": self.last_assessment.get("overall_compliance", 0) if self.last_assessment else 0,
                "active_violations": self.last_assessment.get("total_violations", 0) if self.last_assessment else 0,
            }
        }


# Singleton
compliance_agent = ComplianceAgent()
