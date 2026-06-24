from core.llm import ask_groq

def compliance_agent(tender_text, company_profile):
    prompt = f"""
You are a Compliance Agent.

Check if the company meets tender requirements:
1. Eligibility criteria
2. Certifications
3. Experience clauses
4. Mandatory conditions

Clearly state:
Compliance Status: Fully / Partially / Not Compliant

TENDER:
{tender_text[:3000]}

COMPANY PROFILE:
{company_profile[:3000]}
"""
    return ask_groq(prompt)
