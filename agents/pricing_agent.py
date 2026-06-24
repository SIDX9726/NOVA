from core.llm import ask_groq

def pricing_agent(technical_output):
    """
    PRICING AGENT
    - Uses technical evaluation to reason about commercial feasibility
    - Does NOT calculate numbers
    """

    prompt = f"""
You are a Pricing & Commercial Strategy Agent.

Based on the technical evaluation below:
1. Assess commercial feasibility
2. Identify major cost drivers
3. Suggest pricing approach (fixed / milestone / phased)
4. Highlight financial risks or assumptions

TECHNICAL EVALUATION:
{technical_output}
"""

    result = ask_groq(prompt)

    return {
        "pricing_analysis": result
    }
