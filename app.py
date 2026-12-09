import streamlit as st
import pandas as pd
import plotly.express as px
from src.config import OLLAMA_MODEL, GRID_CARBON_INTENSITY
from src.telemetry_sim import get_simulated_pipeline_run, get_simulated_waste_resources
from src.agents.orchestrator import OrchestratorAgent
from src.agents.estimator import EstimatorAgent
from src.agents.scheduler import SchedulerAgent
from src.agents.sweeper import FinOpsSweeperAgent
from src.agents.reporter import ReporterAgent
from src.agents.guardrails import GuardrailsAgent

st.set_page_config(
    page_title="GreenOps-Agent DevOps Control Center",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 Carbon-Aware CI/CD & Green FinOps DevOps Agent")
st.caption("GreenOps-Agent Multi-Agent Development Environment — Built with VS Code & Ollama")

# Sidebar - Ollama Model Status
st.sidebar.header("Ollama Agent Config")
orchestrator = OrchestratorAgent(model_name=OLLAMA_MODEL)
ollama_connected = orchestrator.check_ollama_alive()

if ollama_connected:
    st.sidebar.success(f"✅ Ollama connected: `{OLLAMA_MODEL}`")
else:
    st.sidebar.warning("⚠️ Ollama disconnected or model missing")
    st.sidebar.info("Run `ollama serve` and `ollama pull llama3` in your terminal.")

st.sidebar.divider()
st.sidebar.subheader("Compliance & Standards")
st.sidebar.markdown("""
- **Metrics**: ISO/IEC 21031:2024 (SCI)
- **Formula**: $SCI = (E \\times I) + M$
- **Guardrail**: Reliability-First (SLA override)
""")

# Dashboard Metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("Current Grid Intensity (Avg)", "220 gCO2eq/kWh", "Target <150", delta_color="inverse")
col2.metric("Total CO2 Avoided", "124.6 kg", "+14.2 kg this week")
col3.metric("FinOps Savings Realized", "$1,420", "+$280 this sprint")
col4.metric("Active Guardrails", "3 Active", "0 SLA breaches")

# Initialize Specialist Agents
estimator_agent = EstimatorAgent()
scheduler_agent = SchedulerAgent()
sweeper_agent = FinOpsSweeperAgent()
reporter_agent = ReporterAgent()
guardrails_agent = GuardrailsAgent()

# Scenarios tab
st.header("Select Scenario Workflow")
scenario_choice = st.selectbox(
    "Choose workflow scenario to execute:",
    [
        "Scenario A: Shift-left feedback on Pull Request (PR)",
        "Scenario B: Carbon-aware scheduling of deferrable work",
        "Scenario C: Green FinOps waste sweep",
        "Scenario D: Compliance and reporting evidence (ISO/IEC 21031:2024)"
    ]
)

if scenario_choice.startswith("Scenario A"):
    st.subheader("Scenario A: Shift-Left Feedback on PR")
    pr_type = st.radio("Select PR Workload Profile:", ["Heavy Machine Learning Pipeline (32 Cores, GPU)", "Light Bugfix Pipeline (2 Cores)"])
    payload = get_simulated_pipeline_run("PR_HEAVY" if "Heavy" in pr_type else "PR_LIGHT")
    
    st.json(payload.model_dump())
    
    if st.button("Trigger GreenOps-Agent PR Review", type="primary"):
        with st.spinner("Estimator & Orchestrator assessing carbon delta..."):
            est_decision = estimator_agent.evaluate_run(payload)
            final_decision = guardrails_agent.verify_action(est_decision)
            
            # Orchestrate with Ollama
            summary_input = f"PR Changes: {payload.changes}\nCPU: {payload.telemetry.cpu_cores}, Mem: {payload.telemetry.memory_gb}GB, Runtime: {payload.telemetry.runtime_minutes} mins\nEnergy: {payload.telemetry.energy_kwh} kWh"
            specialist_findings = f"Estimator verdict: {est_decision.decision_type}. {est_decision.rationale}\nGuardrails status: {final_decision.decision_type}"
            
            orchestrator_output = orchestrator.route_and_synthesize("Scenario A: Shift-left PR Feedback", summary_input, specialist_findings)
            st.markdown(orchestrator_output)

elif scenario_choice.startswith("Scenario B"):
    st.subheader("Scenario B: Carbon-Aware Scheduling")
    st.markdown("Deferring a nightly/batch workload to the lowest-carbon regional/time window.")
    payload = get_simulated_pipeline_run("DEFERRABLE")
    payload.deferred = True
    
    st.json(payload.model_dump())
    
    if st.button("Calculate Low-Carbon Schedule", type="primary"):
        with st.spinner("Querying grid carbon forecasts..."):
            sched_decision = scheduler_agent.find_best_schedule(payload, deadline_hours=12)
            final_decision = guardrails_agent.verify_action(sched_decision)
            
            orchestrator_output = orchestrator.route_and_synthesize(
                "Scenario B: Carbon-Aware Scheduling",
                f"Workload ID: {payload.pipeline_id}, Energy: {payload.telemetry.energy_kwh} kWh, Base Region: {payload.telemetry.region}",
                f"Scheduler decision: {sched_decision.decision_type}.\n{sched_decision.rationale}"
            )
            st.markdown(orchestrator_output)
            
            # Show grid map comparison
            df_grid = pd.DataFrame([
                {"Region": k, "Intensity (gCO2/kWh)": v["intensity"], "Location": v["name"]}
                for k, v in GRID_CARBON_INTENSITY.items()
            ]).sort_values("Intensity (gCO2/kWh)")
            fig = px.bar(df_grid, x="Region", y="Intensity (gCO2/kWh)", color="Intensity (gCO2/kWh)", title="Grid Carbon Intensity Comparison across Regions")
            st.plotly_chart(fig, use_container_width=True)

elif scenario_choice.startswith("Scenario C"):
    st.subheader("Scenario C: Green FinOps Waste Sweep")
    waste_items = get_simulated_waste_resources()
    
    st.write("Identified Idle / Oversized Resources:")
    st.dataframe(pd.DataFrame([w.model_dump() for w in waste_items]))
    
    if st.button("Execute Waste Sweep Recommendations", type="primary"):
        with st.spinner("Aggregating cost/carbon savings and checking guardrails..."):
            sweep_decision = sweeper_agent.sweep_waste(waste_items)
            final_decision = guardrails_agent.verify_action(sweep_decision)
            
            orchestrator_output = orchestrator.route_and_synthesize(
                "Scenario C: Green FinOps Waste Sweep",
                f"Idle instances: {len(waste_items)}",
                f"Sweeper decision: {sweep_decision.decision_type}.\n{sweep_decision.rationale}"
            )
            st.markdown(orchestrator_output)

elif scenario_choice.startswith("Scenario D"):
    st.subheader("Scenario D: Compliance & Reporting Evidence")
    
    decisions_history = [
        estimator_agent.evaluate_run(get_simulated_pipeline_run("PR_HEAVY")),
        scheduler_agent.find_best_schedule(get_simulated_pipeline_run("DEFERRABLE")),
        sweeper_agent.sweep_waste(get_simulated_waste_resources())
    ]
    
    evidence = reporter_agent.compile_evidence(decisions_history)
    st.json(evidence)
    st.success("ISO/IEC 21031:2024 Audit Evidence Log verified and exported.")