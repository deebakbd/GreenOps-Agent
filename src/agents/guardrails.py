from src.models import AgentDecision

class GuardrailsAgent:
    """Ensures reliability, SLA preservation, and safety overrides before executing actions."""
    def verify_action(self, decision: AgentDecision, sla_critical: bool = False) -> AgentDecision:
        # Guardrail #1: Reliability-First Constraint
        if sla_critical and decision.decision_type == "SCHEDULE":
            return AgentDecision(
                agent_name="Guardrails & Safety",
                scenario=decision.scenario,
                decision_type="PASS",
                rationale=f"SLA-critical workload bypass applied. Immediate execution forced despite carbon optimization potential.",
                estimated_savings_co2_g=0.0,
                estimated_savings_usd=0.0,
                confidence_score=1.0,
                audit_trail={"guardrail_triggered": "SLA_CRITICAL_BYPASS", "original_agent": decision.agent_name}
            )
        
        # Guardrail #2: Auto-approve vs Manual Approval Tiers
        if decision.decision_type == "BLOCK" or decision.estimated_savings_usd > 200.0:
            return AgentDecision(
                agent_name="Guardrails & Safety",
                scenario=decision.scenario,
                decision_type="PENDING_APPROVAL",
                rationale=f"High-impact proposal ({decision.agent_name}): {decision.rationale}. Human approval required.",
                estimated_savings_co2_g=decision.estimated_savings_co2_g,
                estimated_savings_usd=decision.estimated_savings_usd,
                confidence_score=decision.confidence_score,
                audit_trail={"approval_tier": "Tier-2 Human-in-the-Loop", "original_decision": decision.decision_type}
            )

        return decision