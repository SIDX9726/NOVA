# ================= IMPORT AGENTS =================
from agents.sales_agent import sales_agent
from agents.technical_agent import technical_agent
from agents.pricing_agent import pricing_agent


class AgentOrchestrator:
    """
    Central brain that coordinates all agents
    (LangGraph-style orchestration)
    """

    def run(self, tender_text: str, company_profile: str):
        # 1️⃣ Sales Understanding
        sales_output = sales_agent(tender_text)

        # 2️⃣ Technical Feasibility
        technical_output = technical_agent(
            tender_text,
            company_profile
        )

        # 3️⃣ Pricing Intelligence
        pricing_output = pricing_agent(technical_output)

        return {
            "sales": sales_output,
            "technical": technical_output,
            "pricing": pricing_output
        }
