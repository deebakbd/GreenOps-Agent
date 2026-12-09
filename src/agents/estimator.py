from src.models import PipelineRun, AgentDecision
from src.config import GRID_CARBON_INTENSITY

class EstimatorAgent:
    """Computes Software Carbon Intensity (SCI) per pipeline run: SCI = (E x I) + M per Pipeline Run"""
    def evaluate_run(self, run: PipelineRun) -> AgentDecision:
        energy_kwh = run.telemetry.energy_kwh
        intensity = GRID_CARBON_INTENSITY.get(run.telemetry.region, {"intensity": 380.0})["intensity"]
        
        # SCI = Energy (kWh) * Carbon Intensity (gCO2eq/kWh) + Embodied margin (estimated at 5%)
        carbon_emissions_g = (energy_kwh * intensity) * 1.05
        estimated_cost_usd = (run.telemetry.cpu_cores * 0.03 + run.telemetry.memory_gb * 0.005) * (run.telemetry.runtime_minutes / 60.0)

        decision_type = "PASS"
        rationale = f"Pipeline consumed {energy_kwh:.3f} kWh at {intensity} gCO2/kWh ({run.telemetry.region}). "
        
        if carbon_emissions_g > 350.0:
            decision_type = "WARN"
            rationale += f"Emissions ({carbon_emissions_g:.1f}g CO2) exceed the soft threshold of 350g. Heavy computing detected on {run.telemetry.cpu_cores} cores."
        else:
            rationale += "Resource consumption remains within safe sustainability parameters."

        return AgentDecision(
            agent_name="Estimator (SCI & Cost)",
            scenario="Shift-left CI Pipeline Evaluation",
            decision_type=decision_type,
            rationale=rationale,
            estimated_savings_co2_g=0.0,
            estimated_savings_usd=0.0,
            confidence_score=0.92,
            audit_trail={
                "formula": "SCI = (E * I) + M",
                "energy_kwh": energy_kwh,
                "intensity_g_co2_kwh": intensity,
                "calculated_g_co2": round(carbon_emissions_g, 2),
                "cost_est_usd": round(estimated_cost_usd, 2)
            }
        )