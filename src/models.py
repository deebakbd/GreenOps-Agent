from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Any

class TelemetryReport(BaseModel):
    cpu_cores: float
    memory_gb: float
    runtime_minutes: float
    energy_kwh: float
    region: str
    grid_intensity_g_co2: float

class PipelineRun(BaseModel):
    pipeline_id: str
    commit_sha: str
    branch: str
    author: str
    changes: List[str]
    telemetry: TelemetryReport
    deferred: bool = False
    scheduled_window: Optional[str] = None

class WasteResource(BaseModel):
    resource_id: str
    resource_type: str  # VM, RDS, EBS, Runner
    region: str
    owner: str
    avg_cpu_pct: float
    cost_monthly_usd: float
    estimated_kwh_monthly: float
    carbon_monthly_g: float
    recommendation: str
    risk_level: str  # Low, Medium, High

class AgentDecision(BaseModel):
    agent_name: str
    scenario: str
    decision_type: str  # PASS, WARN, BLOCK, SCHEDULE, TERMINATE
    rationale: str
    estimated_savings_co2_g: float
    estimated_savings_usd: float
    confidence_score: float  # 0.0 to 1.0
    audit_trail: Dict[str, Any]