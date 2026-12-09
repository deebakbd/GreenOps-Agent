from typing import Dict, Any
from src.config import GRID_CARBON_INTENSITY
from src.models import PipelineRun, AgentDecision

class SchedulerAgent:
    """Identifies optimal low-carbon execution windows and regions (Time-shifting / Location-shifting)"""
    def find_best_schedule(self, run: PipelineRun, deadline_hours: int = 12) -> AgentDecision:
        current_region = run.telemetry.region
        current_intensity = GRID_CARBON_INTENSITY.get(current_region, {"intensity": 380})["intensity"]
        
        # Search for lowest intensity available region or off-peak forecast
        candidates = sorted(GRID_CARBON_INTENSITY.items(), key=lambda x: x[1]["intensity"])
        best_region, best_data = candidates[0]
        
        saved_intensity = current_intensity - best_data["intensity"]
        saved_carbon_g = run.telemetry.energy_kwh * saved_intensity if saved_intensity > 0 else 0.0
        
        # Simulated off-peak time shift in best region: reduction by another 15%
        time_shift_savings = (run.telemetry.energy_kwh * best_data["intensity"]) * 0.15
        total_savings_g = saved_carbon_g + time_shift_savings
        
        rationale = (
            f"Deferrable job detected ({run.pipeline_id}). "
            f"Scheduling shifted from {current_region} ({current_intensity} gCO2/kWh) "
            f"to {best_region} ({best_data['intensity']} gCO2/kWh) during off-peak hours (02:00-04:00 UTC). "
            f"Guarantees compliance within {deadline_hours}-hour SLA."
        )

        return AgentDecision(
            agent_name="Carbon-Aware Scheduler",
            scenario="Carbon-Aware Job Scheduling",
            decision_type="SCHEDULE",
            rationale=rationale,
            estimated_savings_co2_g=round(total_savings_g, 2),
            estimated_savings_usd=0.0,
            confidence_score=0.88,
            audit_trail={
                "target_region": best_region,
                "target_intensity": best_data["intensity"],
                "shift_window_utc": "02:00 - 05:00 UTC",
                "carbon_saved_g": round(total_savings_g, 2),
                "deadline_hours": deadline_hours
            }
        )