import random
from typing import List, Dict
from src.models import PipelineRun, TelemetryReport, WasteResource

def get_simulated_pipeline_run(scenario_type: str) -> PipelineRun:
    """Generates mock telemetry data based on Instana and Kepler-like tracking."""
    if scenario_type == "PR_HEAVY":
        changes = ["Dockerfile updated", "added k8s-heavy-gpu-node.yaml", "ml-training-pipeline.py modified"]
        cpu, mem, mins = 32.0, 64.0, 120.0
    elif scenario_type == "PR_LIGHT":
        changes = ["utils/helpers.py modified", "README.md update", "unit test fix"]
        cpu, mem, mins = 2.0, 4.0, 8.0
    else:
        changes = ["ci/test-suite.yml", "src/core/engine.py"]
        cpu, mem, mins = 8.0, 16.0, 45.0
    
    energy = (cpu * 0.02 + mem * 0.005) * (mins / 60.0) # Kepler simulated kWh
    
    return PipelineRun(
        pipeline_id=f"run-{random.randint(10000, 99999)}",
        commit_sha=f"sha256-{random.randint(100000, 999999)}",
        branch="feature/green-ops-sync",
        author="dev-lead@company.internal",
        changes=changes,
        telemetry=TelemetryReport(
            cpu_cores=cpu,
            memory_gb=mem,
            runtime_minutes=mins,
            energy_kwh=round(energy, 3),
            region="us-east-1",
            grid_intensity_g_co2=380.0
        )
    )

def get_simulated_waste_resources() -> List[WasteResource]:
    return [
        WasteResource(
            resource_id="i-09ab12cd34ef56",
            resource_type="EC2 VM (Always-on Dev)",
            region="us-east-1",
            owner="Team-Alpha",
            avg_cpu_pct=2.4,
            cost_monthly_usd=145.0,
            estimated_kwh_monthly=180.0,
            carbon_monthly_g=68400.0,
            recommendation="Shut down after 6 PM or downsize to t3.small",
            risk_level="Low"
        ),
        WasteResource(
            resource_id="runner-pool-oversized-02",
            resource_type="Self-Hosted CI Runner",
            region="us-east-1",
            owner="Platform-Ops",
            avg_cpu_pct=4.1,
            cost_monthly_usd=320.0,
            estimated_kwh_monthly=420.0,
            carbon_monthly_g=159600.0,
            recommendation="Reduce min capacity in autoscaling group to 1",
            risk_level="Low"
        ),
        WasteResource(
            resource_id="db-staging-unattached",
            resource_type="RDS Postgres (Staging Idle)",
            region="us-west-2",
            owner="Data-Team",
            avg_cpu_pct=1.1,
            cost_monthly_usd=280.0,
            estimated_kwh_monthly=220.0,
            carbon_monthly_g=39600.0,
            recommendation="Snapshot and terminate orphaned staging database",
            risk_level="Medium"
        ),
    ]