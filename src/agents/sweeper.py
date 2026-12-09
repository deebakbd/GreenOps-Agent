from typing import List
from src.models import WasteResource, AgentDecision

class FinOpsSweeperAgent:
    """Identifies unutilized or oversized resources and proposes removal/right-sizing actions."""
    def sweep_waste(self, resources: List[WasteResource]) -> AgentDecision:
        total_saved_cost = sum(r.cost_monthly_usd for r in resources if r.risk_level in ["Low", "Medium"])
        total_saved_carbon = sum(r.carbon_monthly_g for r in resources if r.risk_level in ["Low", "Medium"])
        
        summary = f"Detected {len(resources)} idle/oversized instances across staging and CI runner pools.\n"
        for r in resources:
            summary += f"- {r.resource_id} ({r.resource_type}): {r.avg_cpu_pct}% avg CPU, costing ${r.cost_monthly_usd}/mo, producing {r.carbon_monthly_g/1000:.1f}kg CO2/mo. Recommended: {r.recommendation}.\n"

        return AgentDecision(
            agent_name="FinOps Sweeper",
            scenario="Waste Clean Sweep",
            decision_type="WARN",
            rationale=summary,
            estimated_savings_co2_g=round(total_saved_carbon, 2),
            estimated_savings_usd=round(total_saved_cost, 2),
            confidence_score=0.95,
            audit_trail={
                "swept_count": len(resources),
                "potential_monthly_savings_usd": round(total_saved_cost, 2),
                "potential_monthly_savings_co2_kg": round(total_saved_carbon / 1000.0, 2)
            }
        )