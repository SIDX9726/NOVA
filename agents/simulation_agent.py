from core.llm import ask_groq


def simulation_agent(
    sales_output,
    technical_output,
    pricing_output,
    risk_output,
    compliance_output,
    scenario_type="Balanced"
):
    """
    Simulation Agent
    ----------------
    Runs what-if bid strategy simulations based on assumptions.
    This agent does NOT generate final decisions,
    it compares alternative bidding strategies.
    """

    scenario_instructions = {
        "Aggressive": """
        Assume aggressive pricing to maximize win probability.
        Accept moderate risk.
        Optimize for faster delivery timelines.
        """,

        "Balanced": """
        Assume balanced pricing and delivery.
        Maintain reasonable margins.
        Keep risk and compliance well-controlled.
        """,

        "Conservative": """
        Assume conservative pricing to maximize margins.
        Minimize operational and delivery risks.
        Focus on strict compliance.
        """
    }

    assumption = scenario_instructions.get(
        scenario_type,
        scenario_instructions["Balanced"]
    )

    prompt = f"""
You are a Bid Strategy Simulation Agent.

Your task is to simulate a bidding strategy under the following assumption:

{assumption}

You are provided with analysis from other agents.

SALES ANALYSIS:
{sales_output}

TECHNICAL ANALYSIS:
{technical_output}

PRICING ANALYSIS:
{pricing_output}

RISK ANALYSIS:
{risk_output}

COMPLIANCE ANALYSIS:
{compliance_output}

Generate:
1. Expected win probability (Low / Medium / High)
2. Margin impact (Low / Medium / High)
3. Risk exposure (Low / Medium / High)
4. One-line recommendation for this scenario

Keep the response concise and structured.
"""

    result = ask_groq(prompt)

    return {
        "scenario": scenario_type,
        "analysis": result
    }
