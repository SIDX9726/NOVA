from core.llm import ask_groq

def risk_agent(tender_text):
    prompt = f"""
You are a Risk Analysis Agent for government tenders.

Analyze the tender and identify:
1. Commercial risks
2. Timeline risks
3. Legal / penalty risks
4. Dependency risks

Provide output in bullet points and end with:
Overall Risk Level: Low / Medium / High

TENDER:
{tender_text[:4000]}
"""
    return ask_groq(prompt)
