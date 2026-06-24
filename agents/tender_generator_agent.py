from core.llm import ask_groq

def tender_generator_agent(inputs: dict):
    """
    AI-assisted tender drafting (vendor-aligned, safe draft)
    """

    prompt = f"""
You are an expert procurement consultant.

Create a PROFESSIONAL TENDER DRAFT (NOT FINAL).
This is an AI-assisted draft to help organizations
attract qualified vendors.

Project Objective:
{inputs['objective']}

Estimated Budget:
{inputs['budget']}

Expected Timeline:
{inputs['timeline']}

Mandatory Compliance:
{inputs['compliance']}

Generate sections:
1. Tender Overview
2. Scope of Work
3. Eligibility Criteria
4. Submission Timeline
5. Evaluation Criteria
6. Disclaimer (Draft only)

Keep language formal and neutral.
"""

    return ask_groq(prompt)
