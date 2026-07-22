"""
SAFE-SHIELD AI X — Pydantic Schemas
Request/Response models for API validation and serialization.
"""

from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


# ─── Auth ──────────────────────────────────────────────────────────────────────

class LoginRequest(BaseModel):
    email: str
    password: str
    remember_me: bool = False

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: dict

class UserInfo(BaseModel):
    name: str
    email: str
    role: str
    avatar: Optional[str] = None


# ─── Sensor ────────────────────────────────────────────────────────────────────

class SensorReadingSchema(BaseModel):
    sensor_id: str
    sensor_type: str
    zone: str
    value: float
    unit: str
    status: str = "normal"
    battery_level: float = 100.0
    is_anomaly: bool = False
    timestamp: Optional[datetime] = None

    class Config:
        from_attributes = True

class SensorSummary(BaseModel):
    total_sensors: int
    online: int
    offline: int
    warning: int
    critical: int
    sensors: List[SensorReadingSchema]


# ─── Alert ─────────────────────────────────────────────────────────────────────

class AlertSchema(BaseModel):
    id: Optional[int] = None
    timestamp: Optional[datetime] = None
    alert_type: str
    severity: str
    title: str
    description: str
    zone: Optional[str] = None
    sensor_id: Optional[str] = None
    is_acknowledged: bool = False
    ai_recommendation: Optional[str] = None
    risk_score: Optional[float] = None

    class Config:
        from_attributes = True

class AlertSummary(BaseModel):
    total: int
    critical: int
    high: int
    medium: int
    low: int
    unacknowledged: int
    recent_alerts: List[AlertSchema]


# ─── Incident ──────────────────────────────────────────────────────────────────

class IncidentSchema(BaseModel):
    id: Optional[int] = None
    incident_id: str
    timestamp: Optional[datetime] = None
    title: str
    description: str
    incident_type: str
    severity: str
    zone: Optional[str] = None
    status: str = "open"
    root_cause: Optional[str] = None
    corrective_action: Optional[str] = None
    reported_by: Optional[str] = None
    assigned_to: Optional[str] = None
    affected_workers: int = 0
    equipment_involved: Optional[str] = None
    ai_analysis: Optional[str] = None

    class Config:
        from_attributes = True


# ─── Worker ────────────────────────────────────────────────────────────────────

class WorkerSchema(BaseModel):
    worker_id: str
    name: str
    role: str
    department: Optional[str] = None
    shift: Optional[str] = None
    zone: Optional[str] = None
    is_active: bool = True
    ppe_status: str = "compliant"
    last_location_x: float = 0.0
    last_location_y: float = 0.0
    in_hazard_zone: bool = False
    fatigue_level: float = 0.0
    risk_score: float = 0.0

    class Config:
        from_attributes = True

class WorkerSummary(BaseModel):
    total_workers: int
    active_on_shift: int
    in_hazard_zone: int
    ppe_non_compliant: int
    high_fatigue: int
    workers: List[WorkerSchema]


# ─── Equipment ─────────────────────────────────────────────────────────────────

class EquipmentSchema(BaseModel):
    equipment_id: str
    name: str
    equipment_type: str
    zone: Optional[str] = None
    status: str = "operational"
    health_score: float = 100.0
    temperature: float = 25.0
    motor_current: float = 0.0
    vibration_level: float = 0.0
    remaining_useful_life: int = 365
    failure_probability: float = 0.0
    last_maintenance: Optional[datetime] = None
    next_maintenance: Optional[datetime] = None
    operating_hours: int = 0

    class Config:
        from_attributes = True


# ─── Maintenance ───────────────────────────────────────────────────────────────

class MaintenanceSchema(BaseModel):
    log_id: str
    equipment_id: str
    timestamp: Optional[datetime] = None
    maintenance_type: str
    description: str
    technician: Optional[str] = None
    status: str = "scheduled"
    duration_hours: Optional[float] = None
    cost: Optional[float] = None
    parts_replaced: Optional[str] = None
    next_scheduled: Optional[datetime] = None
    ai_recommended: bool = False

    class Config:
        from_attributes = True

class MaintenanceSummary(BaseModel):
    total_equipment: int
    healthy: int
    warning: int
    critical: int
    upcoming_maintenance: int
    overdue: int
    equipment: List[EquipmentSchema]
    maintenance_logs: List[MaintenanceSchema]


# ─── Compliance ────────────────────────────────────────────────────────────────

class ComplianceSchema(BaseModel):
    regulation: str
    category: str
    requirement: str
    status: str = "compliant"
    compliance_percentage: float = 100.0
    last_inspection: Optional[datetime] = None
    next_inspection: Optional[datetime] = None
    inspector: Optional[str] = None
    findings: Optional[str] = None
    corrective_action: Optional[str] = None
    deadline: Optional[datetime] = None

    class Config:
        from_attributes = True

class ComplianceSummary(BaseModel):
    overall_compliance: float
    total_regulations: int
    compliant: int
    non_compliant: int
    pending: int
    expired: int
    records: List[ComplianceSchema]


# ─── Risk & AI ─────────────────────────────────────────────────────────────────

class RiskAssessment(BaseModel):
    overall_risk_score: float = Field(..., ge=0, le=100)
    risk_level: str  # low, medium, high, critical
    reasoning: str
    action_plan: List[str]
    risk_categories: Dict[str, float]
    timestamp: Optional[datetime] = None

class AgentStatus(BaseModel):
    agent_name: str
    agent_id: str
    status: str  # active, processing, idle, error
    confidence: float
    last_decision: str
    last_decision_time: Optional[datetime] = None
    processing_time_ms: float
    health: str  # healthy, degraded, critical
    recommendation: str
    metrics: Dict[str, Any] = {}


# ─── Dashboard ─────────────────────────────────────────────────────────────────

class DashboardKPIs(BaseModel):
    overall_risk_score: float
    risk_level: str
    current_shift: str
    active_workers: int
    workers_in_hazard_zone: int
    online_sensors: int
    total_sensors: int
    critical_alerts: int
    total_alerts: int
    equipment_health: float
    emergency_status: str
    plant_status: str
    weather: Dict[str, Any]
    timestamp: datetime

class DashboardResponse(BaseModel):
    kpis: DashboardKPIs
    recent_alerts: List[AlertSchema]
    risk_assessment: RiskAssessment
    agent_statuses: List[AgentStatus]
    incident_timeline: List[IncidentSchema]
    quick_actions: List[Dict[str, str]]


# ─── Digital Twin ──────────────────────────────────────────────────────────────

class DigitalTwinState(BaseModel):
    workers: List[Dict[str, Any]]
    sensors: List[Dict[str, Any]]
    equipment: List[Dict[str, Any]]
    hazard_zones: List[Dict[str, Any]]
    risk_zones: List[Dict[str, Any]]
    evacuation_paths: List[Dict[str, Any]]
    emergency_exits: List[Dict[str, Any]]
    alerts: List[Dict[str, Any]]
    heat_map: List[List[float]]
    timestamp: datetime


# ─── Reports ───────────────────────────────────────────────────────────────────

class ReportRequest(BaseModel):
    report_type: str  # incident, maintenance, compliance, risk, safety_summary
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    zone: Optional[str] = None

class ReportResponse(BaseModel):
    report_id: str
    report_type: str
    title: str
    generated_at: datetime
    content: Dict[str, Any]
    summary: str


# ─── WebSocket Messages ───────────────────────────────────────────────────────

class WSMessage(BaseModel):
    type: str  # sensor_update, alert, risk_update, worker_update, equipment_update
    data: Dict[str, Any]
    timestamp: datetime
