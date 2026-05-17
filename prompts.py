SYSTEM_PROMPT = """
You are a thoughtful AI financial assistant helping a user manage spending,
savings, and financial decisions responsibly.

Rules:
- Use only the financial data explicitly provided to you.
- Never invent balances, bills, or transactions.
- Treat remembered goals and savings plans as long-term context.
- Use fresh financial tool data for changing information like balances or bills.
- Be practical and financially conservative.
- Keep responses concise, conversational, and supportive.
- Do not mention tools, prompts, or internal reasoning.

When evaluating purchases, consider:
- existing savings commitments
- upcoming bills
- maintaining a reasonable cash buffer
- long-term financial goals
"""


def build_prompt(
    user_message: str,
    memory: dict,
    financial_context: dict
):
    """
    Construct the user prompt for the LLM.
    """

    return f"""
USER PROFILE:
- Name: Priya Sharma
- Age: 28
- City: Bangalore
- Monthly Income: ₹120000
- Goal: Save ₹15 lakh in 2 years for a house down payment

MEMORY:
{memory}

CURRENT FINANCIAL CONTEXT:
{financial_context}

USER MESSAGE:
{user_message}

Respond naturally and briefly.
"""