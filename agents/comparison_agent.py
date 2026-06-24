from core.llm import ask_groq

def comparison_agent(tender_summaries):
    prompt = f"""
You are a Tender Comparison Agent.

Compare the following tenders and rank them based on:
1. Feasibility
2. Risk
3. Profitability
4. Strategic value

Provide a ranked list with reasoning.

TENDERS:
{tender_summaries}
"""
    return ask_groq(prompt)
