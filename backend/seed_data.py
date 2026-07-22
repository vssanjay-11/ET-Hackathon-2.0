"""
SAFE-SHIELD AI X — Seed Data Generator
Creates realistic sample data for the industrial safety platform.
"""

import datetime
import random
from database import SessionLocal, init_db
from models import (
    Worker, Equipment, MaintenanceLog, Incident,
    ComplianceRecord, Permit, Alert
)


def seed_workers(db):
    """Seed realistic worker profiles for an industrial plant."""
    workers = [
        {"worker_id": "WK-001", "name": "Rajesh Kumar", "role": "Plant Operator", "department": "Operations", "shift": "morning", "zone": "Zone-A", "rfid_tag": "RFID-001"},
        {"worker_id": "WK-002", "name": "Suresh Patel", "role": "Safety Officer", "department": "Safety", "shift": "morning", "zone": "Zone-B", "rfid_tag": "RFID-002"},
        {"worker_id": "WK-003", "name": "Anil Sharma", "role": "Maintenance Tech", "department": "Maintenance", "shift": "morning", "zone": "Zone-C", "rfid_tag": "RFID-003"},
        {"worker_id": "WK-004", "name": "Priya Singh", "role": "Chemical Engineer", "department": "Process", "shift": "morning", "zone": "Zone-A", "rfid_tag": "RFID-004"},
        {"worker_id": "WK-005", "name": "Mohammed Ali", "role": "Electrician", "department": "Electrical", "shift": "afternoon", "zone": "Zone-D", "rfid_tag": "RFID-005"},
        {"worker_id": "WK-006", "name": "Deepak Verma", "role": "Welder", "department": "Fabrication", "shift": "morning", "zone": "Zone-E", "rfid_tag": "RFID-006"},
        {"worker_id": "WK-007", "name": "Lakshmi Devi", "role": "Quality Inspector", "department": "Quality", "shift": "morning", "zone": "Zone-B", "rfid_tag": "RFID-007"},
        {"worker_id": "WK-008", "name": "Vikram Reddy", "role": "Supervisor", "department": "Operations", "shift": "afternoon", "zone": "Zone-A", "rfid_tag": "RFID-008"},
        {"worker_id": "WK-009", "name": "Amit Joshi", "role": "Crane Operator", "department": "Logistics", "shift": "morning", "zone": "Zone-F", "rfid_tag": "RFID-009"},
        {"worker_id": "WK-010", "name": "Sunita Rao", "role": "Lab Technician", "department": "Lab", "shift": "morning", "zone": "Zone-G", "rfid_tag": "RFID-010"},
        {"worker_id": "WK-011", "name": "Ravi Chandran", "role": "Boiler Operator", "department": "Utilities", "shift": "afternoon", "zone": "Zone-C", "rfid_tag": "RFID-011"},
        {"worker_id": "WK-012", "name": "Karthik Nair", "role": "Instrumentation Tech", "department": "Instrumentation", "shift": "morning", "zone": "Zone-D", "rfid_tag": "RFID-012"},
        {"worker_id": "WK-013", "name": "Farhan Sheikh", "role": "Fire Safety Officer", "department": "Safety", "shift": "morning", "zone": "Zone-A", "rfid_tag": "RFID-013"},
        {"worker_id": "WK-014", "name": "Gopal Mishra", "role": "Fitter", "department": "Maintenance", "shift": "afternoon", "zone": "Zone-E", "rfid_tag": "RFID-014"},
        {"worker_id": "WK-015", "name": "Ananya Das", "role": "HSE Manager", "department": "HSE", "shift": "morning", "zone": "Zone-B", "rfid_tag": "RFID-015"},
    ]

    for w in workers:
        worker = Worker(
            worker_id=w["worker_id"],
            name=w["name"],
            role=w["role"],
            department=w["department"],
            shift=w["shift"],
            zone=w["zone"],
            rfid_tag=w["rfid_tag"],
            is_active=True,
            ppe_status=random.choice(["compliant", "compliant", "compliant", "partial"]),
            last_location_x=random.uniform(50, 750),
            last_location_y=random.uniform(50, 450),
            fatigue_level=random.uniform(0, 30),
            risk_score=random.uniform(0, 25),
            emergency_contact=f"+91-{random.randint(7000000000, 9999999999)}",
            certification_expiry=datetime.datetime.utcnow() + datetime.timedelta(days=random.randint(30, 365)),
        )
        db.add(worker)


def seed_equipment(db):
    """Seed industrial equipment data."""
    equipment_list = [
        {"equipment_id": "EQ-001", "name": "Blast Furnace #1", "equipment_type": "Furnace", "zone": "Zone-A", "manufacturer": "Danieli", "model": "BF-2000"},
        {"equipment_id": "EQ-002", "name": "Rotary Kiln", "equipment_type": "Kiln", "zone": "Zone-B", "manufacturer": "FLSmidth", "model": "RK-450"},
        {"equipment_id": "EQ-003", "name": "Compressor Unit A", "equipment_type": "Compressor", "zone": "Zone-C", "manufacturer": "Atlas Copco", "model": "GA-250"},
        {"equipment_id": "EQ-004", "name": "Cooling Tower #1", "equipment_type": "Cooling System", "zone": "Zone-D", "manufacturer": "SPX Cooling", "model": "CT-800"},
        {"equipment_id": "EQ-005", "name": "Chemical Reactor R1", "equipment_type": "Reactor", "zone": "Zone-E", "manufacturer": "Alfa Laval", "model": "CR-500"},
        {"equipment_id": "EQ-006", "name": "Conveyor Belt System", "equipment_type": "Conveyor", "zone": "Zone-F", "manufacturer": "Continental", "model": "CBS-1200"},
        {"equipment_id": "EQ-007", "name": "Boiler Unit B2", "equipment_type": "Boiler", "zone": "Zone-C", "manufacturer": "Babcock & Wilcox", "model": "BW-300"},
        {"equipment_id": "EQ-008", "name": "Turbine Generator", "equipment_type": "Generator", "zone": "Zone-D", "manufacturer": "Siemens", "model": "SGT-400"},
        {"equipment_id": "EQ-009", "name": "Hydraulic Press HP3", "equipment_type": "Press", "zone": "Zone-E", "manufacturer": "Schuler", "model": "HP-3000"},
        {"equipment_id": "EQ-010", "name": "CNC Milling Machine", "equipment_type": "CNC", "zone": "Zone-F", "manufacturer": "DMG Mori", "model": "CMX-600"},
        {"equipment_id": "EQ-011", "name": "Overhead Crane #2", "equipment_type": "Crane", "zone": "Zone-A", "manufacturer": "Konecranes", "model": "CXT-50"},
        {"equipment_id": "EQ-012", "name": "Exhaust Fan System", "equipment_type": "Ventilation", "zone": "Zone-G", "manufacturer": "Howden", "model": "EFS-200"},
    ]

    for e in equipment_list:
        equipment = Equipment(
            equipment_id=e["equipment_id"],
            name=e["name"],
            equipment_type=e["equipment_type"],
            zone=e["zone"],
            manufacturer=e["manufacturer"],
            model=e["model"],
            status=random.choice(["operational", "operational", "operational", "warning"]),
            health_score=random.uniform(65, 100),
            temperature=random.uniform(30, 80),
            motor_current=random.uniform(10, 50),
            vibration_level=random.uniform(0.1, 3.0),
            remaining_useful_life=random.randint(30, 500),
            failure_probability=random.uniform(0, 0.15),
            last_maintenance=datetime.datetime.utcnow() - datetime.timedelta(days=random.randint(5, 60)),
            next_maintenance=datetime.datetime.utcnow() + datetime.timedelta(days=random.randint(5, 45)),
            installation_date=datetime.datetime.utcnow() - datetime.timedelta(days=random.randint(365, 2000)),
            operating_hours=random.randint(5000, 50000),
        )
        db.add(equipment)


def seed_maintenance_logs(db):
    """Seed maintenance history records."""
    logs = [
        {"log_id": "ML-001", "equipment_id": "EQ-001", "maintenance_type": "preventive", "description": "Annual furnace lining inspection and refractory repair", "technician": "Anil Sharma", "status": "completed", "duration_hours": 16},
        {"log_id": "ML-002", "equipment_id": "EQ-003", "maintenance_type": "corrective", "description": "Compressor valve replacement due to pressure loss", "technician": "Gopal Mishra", "status": "completed", "duration_hours": 4},
        {"log_id": "ML-003", "equipment_id": "EQ-005", "maintenance_type": "predictive", "description": "AI-recommended bearing replacement — vibration anomaly detected", "technician": "Karthik Nair", "status": "scheduled", "duration_hours": 6, "ai_recommended": True},
        {"log_id": "ML-004", "equipment_id": "EQ-007", "maintenance_type": "preventive", "description": "Boiler tube inspection and safety valve testing", "technician": "Ravi Chandran", "status": "in_progress", "duration_hours": 8},
        {"log_id": "ML-005", "equipment_id": "EQ-008", "maintenance_type": "predictive", "description": "Turbine blade erosion monitoring — scheduled replacement", "technician": "Anil Sharma", "status": "scheduled", "duration_hours": 24, "ai_recommended": True},
        {"log_id": "ML-006", "equipment_id": "EQ-010", "maintenance_type": "corrective", "description": "CNC spindle motor overheating — coolant system flush", "technician": "Gopal Mishra", "status": "completed", "duration_hours": 3},
        {"log_id": "ML-007", "equipment_id": "EQ-006", "maintenance_type": "preventive", "description": "Conveyor belt tension adjustment and roller inspection", "technician": "Anil Sharma", "status": "overdue", "duration_hours": 5},
    ]

    for l in logs:
        log = MaintenanceLog(
            log_id=l["log_id"],
            equipment_id=l["equipment_id"],
            maintenance_type=l["maintenance_type"],
            description=l["description"],
            technician=l["technician"],
            status=l["status"],
            duration_hours=l["duration_hours"],
            cost=random.uniform(5000, 200000),
            ai_recommended=l.get("ai_recommended", False),
            timestamp=datetime.datetime.utcnow() - datetime.timedelta(days=random.randint(1, 30)),
            next_scheduled=datetime.datetime.utcnow() + datetime.timedelta(days=random.randint(7, 60)),
        )
        db.add(log)


def seed_incidents(db):
    """Seed historical incident data."""
    incidents = [
        {
            "incident_id": "INC-2026-001", "title": "Minor Gas Leak in Zone-A",
            "description": "Hydrogen sulfide leak detected near blast furnace inlet pipe. Concentration reached 12 ppm. Workers evacuated within 3 minutes.",
            "incident_type": "gas_leak", "severity": "high", "zone": "Zone-A", "status": "resolved",
            "root_cause": "Corroded flange gasket on H2S supply line",
            "corrective_action": "Replaced all flange gaskets in Zone-A. Added monthly ultrasonic thickness testing.",
            "affected_workers": 8, "equipment_involved": "EQ-001"
        },
        {
            "incident_id": "INC-2026-002", "title": "Electrical Short Circuit in Zone-D",
            "description": "Short circuit in motor control panel caused brief fire. Automatic suppression activated. No injuries.",
            "incident_type": "fire", "severity": "medium", "zone": "Zone-D", "status": "closed",
            "root_cause": "Moisture ingress in MCC panel due to failed seal",
            "corrective_action": "Replaced panel seals. Installed humidity sensors in all MCC rooms.",
            "affected_workers": 3, "equipment_involved": "EQ-008"
        },
        {
            "incident_id": "INC-2026-003", "title": "Worker Slip in Wet Zone",
            "description": "Worker WK-006 slipped on wet floor near cooling tower area. Minor bruise reported. First aid administered.",
            "incident_type": "slip_fall", "severity": "low", "zone": "Zone-D", "status": "closed",
            "root_cause": "Missing anti-slip mats near cooling water overflow drain",
            "corrective_action": "Installed anti-slip mats. Added wet floor warning signs. Modified drainage.",
            "affected_workers": 1, "equipment_involved": "EQ-004"
        },
        {
            "incident_id": "INC-2026-004", "title": "Unauthorized Entry in Confined Space",
            "description": "Worker WK-014 entered confined reactor space without valid permit. Detected by RFID monitoring system.",
            "incident_type": "unauthorized_access", "severity": "high", "zone": "Zone-E", "status": "resolved",
            "root_cause": "Inadequate permit-to-work communication during shift handover",
            "corrective_action": "Implemented digital permit verification at entry points. Mandatory safety briefing for every shift.",
            "affected_workers": 1, "equipment_involved": "EQ-005"
        },
    ]

    for inc in incidents:
        incident = Incident(
            incident_id=inc["incident_id"],
            title=inc["title"],
            description=inc["description"],
            incident_type=inc["incident_type"],
            severity=inc["severity"],
            zone=inc["zone"],
            status=inc["status"],
            root_cause=inc["root_cause"],
            corrective_action=inc["corrective_action"],
            affected_workers=inc["affected_workers"],
            equipment_involved=inc["equipment_involved"],
            reported_by="Safety System AI",
            assigned_to="Suresh Patel",
            timestamp=datetime.datetime.utcnow() - datetime.timedelta(days=random.randint(1, 90)),
            ai_analysis=f"AI Analysis: Root cause correlates with historical patterns. Preventive measures recommended to avoid recurrence.",
        )
        db.add(incident)


def seed_compliance(db):
    """Seed regulatory compliance records."""
    regulations = [
        {"regulation": "Factories Act 1948", "category": "General Safety", "requirement": "Safety committee formation and monthly meetings", "status": "compliant", "compliance_percentage": 95},
        {"regulation": "Factories Act 1948", "category": "Worker Welfare", "requirement": "Adequate ventilation, lighting, and sanitation facilities", "status": "compliant", "compliance_percentage": 92},
        {"regulation": "PESO (Petroleum & Explosives Safety Organization)", "category": "Hazardous Material Storage", "requirement": "Licensed storage of flammable materials with PESO certification", "status": "compliant", "compliance_percentage": 88},
        {"regulation": "PESO", "category": "Explosive Handling", "requirement": "Certified personnel for explosive material handling", "status": "pending", "compliance_percentage": 75},
        {"regulation": "DGMS (Directorate General of Mines Safety)", "category": "Mine Safety", "requirement": "Annual safety audit and report submission", "status": "compliant", "compliance_percentage": 90},
        {"regulation": "DGMS", "category": "Ventilation Standards", "requirement": "Minimum air quality standards in underground operations", "status": "compliant", "compliance_percentage": 93},
        {"regulation": "Fire Safety Act", "category": "Fire Prevention", "requirement": "Fire NOC from local fire department", "status": "compliant", "compliance_percentage": 100},
        {"regulation": "Fire Safety Act", "category": "Emergency Preparedness", "requirement": "Quarterly fire drills and evacuation rehearsals", "status": "non_compliant", "compliance_percentage": 60},
        {"regulation": "Environment Protection Act", "category": "Emission Control", "requirement": "Stack emission monitoring and CPCB compliance", "status": "compliant", "compliance_percentage": 85},
        {"regulation": "BOCW Act", "category": "Construction Safety", "requirement": "Safety net and harness for height work above 3m", "status": "compliant", "compliance_percentage": 91},
        {"regulation": "IS 3786 / IS 2148", "category": "PPE Standards", "requirement": "BIS-certified PPE procurement and usage compliance", "status": "pending", "compliance_percentage": 78},
        {"regulation": "Chemical Accidents Rules", "category": "MSDS Compliance", "requirement": "Material Safety Data Sheets available at all chemical storage points", "status": "compliant", "compliance_percentage": 96},
    ]

    for r in regulations:
        record = ComplianceRecord(
            regulation=r["regulation"],
            category=r["category"],
            requirement=r["requirement"],
            status=r["status"],
            compliance_percentage=r["compliance_percentage"],
            last_inspection=datetime.datetime.utcnow() - datetime.timedelta(days=random.randint(10, 120)),
            next_inspection=datetime.datetime.utcnow() + datetime.timedelta(days=random.randint(15, 90)),
            inspector=random.choice(["Dr. S. Raghavan", "Inspector K. Menon", "Chief Inspector R. Bansal"]),
        )
        db.add(record)


def seed_permits(db):
    """Seed active work permits."""
    permits = [
        {"permit_id": "PTW-001", "permit_type": "hot_work", "zone": "Zone-A", "issued_to": "Deepak Verma", "workers_involved": 3, "risk_assessment": "Medium risk — welding near fuel lines. Fire watch required."},
        {"permit_id": "PTW-002", "permit_type": "confined_space", "zone": "Zone-E", "issued_to": "Anil Sharma", "workers_involved": 2, "risk_assessment": "High risk — oxygen-deficient atmosphere possible. Gas monitoring mandatory."},
        {"permit_id": "PTW-003", "permit_type": "electrical", "zone": "Zone-D", "issued_to": "Mohammed Ali", "workers_involved": 1, "risk_assessment": "Medium risk — LOTO procedure mandatory. Arc flash PPE required."},
        {"permit_id": "PTW-004", "permit_type": "height", "zone": "Zone-F", "issued_to": "Gopal Mishra", "workers_involved": 2, "risk_assessment": "High risk — work above 6m. Full body harness and lifeline required."},
    ]

    for p in permits:
        permit = Permit(
            permit_id=p["permit_id"],
            permit_type=p["permit_type"],
            zone=p["zone"],
            issued_to=p["issued_to"],
            issued_by="Ananya Das",
            workers_involved=p["workers_involved"],
            risk_assessment=p["risk_assessment"],
            safety_measures="PPE mandatory. Communication devices active. Buddy system enforced.",
            issued_at=datetime.datetime.utcnow() - datetime.timedelta(hours=random.randint(1, 8)),
            expires_at=datetime.datetime.utcnow() + datetime.timedelta(hours=random.randint(2, 12)),
            status="active",
        )
        db.add(permit)


def seed_all():
    """Run all seed functions."""
    init_db()
    db = SessionLocal()
    try:
        # Check if data already exists
        if db.query(Worker).first():
            print("[SEED] Data already exists. Skipping seed.")
            return

        print("[SEED] Seeding workers...")
        seed_workers(db)
        print("[SEED] Seeding equipment...")
        seed_equipment(db)
        print("[SEED] Seeding maintenance logs...")
        seed_maintenance_logs(db)
        print("[SEED] Seeding incidents...")
        seed_incidents(db)
        print("[SEED] Seeding compliance records...")
        seed_compliance(db)
        print("[SEED] Seeding permits...")
        seed_permits(db)

        db.commit()
        print("[SEED] [OK] All sample data seeded successfully.")
    except Exception as e:
        db.rollback()
        print(f"[SEED] [ERROR] Error seeding data: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_all()
