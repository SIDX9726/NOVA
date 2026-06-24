from core.llm import ask_groq

def sales_agent(rfp_text):
    """
    SALES AGENT
    - Understands tender at business level
    - First agent in pipeline
    """

    prompt = f"""
You are a Sales Agent in a tender intelligence system.

Extract clearly:
1. Short RFP summary (2–3 lines)
2. Eligibility criteria
3. Submission deadline
4. Bid suitability (High / Medium / Low)

TENDER DOCUMENT:
{rfp_text[:4000]}
"""

    result = ask_groq(prompt)

    return {
        "sales_analysis": result
    }
