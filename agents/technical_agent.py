from core.llm import ask_groq

def technical_agent(rfp_text, oem_capabilities):
    """
    TECHNICAL AGENT
    - Matches tender requirements with company capability
    """

    prompt = f"""
You are a Technical Evaluation Agent.

Your task:
1. Identify key technical requirements from the tender
2. Compare them with company capabilities
3. Highlight compliance level
4. Mention technical gaps or risks

TENDER REQUIREMENTS:
{rfp_text[:3000]}

COMPANY CAPABILITIES:
{oem_capabilities[:3000]}
"""

    result = ask_groq(prompt)

    return {
        "technical_evaluation": result
    }
