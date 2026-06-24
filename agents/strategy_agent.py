from core.llm import ask_groq

def strategy_agent(sales, technical, pricing, risk, compliance):
    prompt = f"""
You are a Strategic Decision Agent.

Based on the following inputs, decide whether to BID or NOT BID.

SALES ANALYSIS:
{sales}

TECHNICAL EVALUATION:
{technical}

PRICING INSIGHT:
{pricing}

RISK ASSESSMENT:
{risk}

COMPLIANCE REPORT:
{compliance}

Give:
1. Final Decision (BID / NO-BID)
2. Confidence Level (High / Medium / Low)
3. Justification (max 5 lines)
"""
    return ask_groq(prompt)
