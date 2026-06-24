from core.llm import ask_groq

def memory_agent(tender_text):
    prompt = f"""
You are a Memory & Learning Agent.

Based on historical tender patterns:
1. Identify similar tenders
2. Expected success probability
3. Common failure reasons

Keep response concise.

TENDER:
{tender_text[:4000]}
"""
    return ask_groq(prompt)
