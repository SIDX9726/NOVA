from core.llm import ask_groq

def master_agent(agent_outputs):
    """
    MASTER AGENT
    - Synthesizes outputs from all agents
    - Generates final RFP response
    """

    prompt = f"""
You are a Senior Proposal Architect.

Using the following agent inputs:
- Sales analysis
- Technical evaluation
- Pricing strategy

Generate a professional RFP response with:
1. Executive Summary
2. Understanding of Requirements
3. Technical Compliance Statement
4. Commercial Overview
5. Risks & Assumptions
6. Conclusion

AGENT INPUTS:
{agent_outputs}
"""

    result = ask_groq(prompt)

    return result

