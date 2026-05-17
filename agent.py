import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()



from tools import (
    get_recent_transactions,
    get_account_balance,
    get_upcoming_bills,
    set_reminder,
    CURRENT_SESSION,
)

from memory import (
    load_memory,
    update_savings_plan,
    update_behavioral_note,
    add_reminder,
)

from prompts import SYSTEM_PROMPT, build_prompt

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


SESSION_1_MESSAGES = [
    "I just got my salary credited. Help me figure out how much I can realistically save this month.",

    "I feel like I'm spending too much on food delivery. How much did I actually spend on it last month?",

    "Okay that's worse than I thought. Let's say I want to cut that in half AND put aside ₹30,000 for my house fund this month — is that realistic given my upcoming bills?",

    "Got it. Remind me to actually transfer the ₹30,000 to my house fund on the 25th."
]


SESSION_2_MESSAGES = [
    "Hey, my colleague is selling his MacBook for ₹80,000, barely used. I've been wanting to upgrade. Should I buy it?"
]


def call_llm(user_message, memory, financial_context):

    prompt = build_prompt(
        user_message=user_message,
        memory=memory,
        financial_context=financial_context
    )

    print("\n[LLM CONTEXT]")
    print(prompt)

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
    )

    return response.choices[0].message.content


def calculate_food_delivery_spend(txns):

    return sum(
        abs(txn["amount"])
        for txn in txns
        if txn["category"] == "food_delivery"
    )


def calculate_upcoming_bills_total(bills):

    return sum(bill["amount"] for bill in bills)



def handle_message(user_message, memory):

    financial_context = {}

    if "macbook" in user_message.lower():

        print("\n[TOOL CALL] get_account_balance")
        balances = get_account_balance()
        print("[TOOL RESULT]", balances)

        print("\n[TOOL CALL] get_upcoming_bills")
        bills = get_upcoming_bills()
        print("[TOOL RESULT]", bills)

        upcoming_total = calculate_upcoming_bills_total(bills)

        remaining_after_purchase = (
            balances["checking"]
            - 80000
            - upcoming_total
        )

        print(
            f"\n[CALCULATION] Remaining after MacBook purchase and bills = ₹{remaining_after_purchase}"
        )

        financial_context = {
            "balances": balances,
            "upcoming_bills_total": upcoming_total,
            "planned_house_transfer": memory.get(
                "active_savings_plan",
                {}
            ),
            "remaining_after_purchase": remaining_after_purchase,
        }
    
    elif "remind me" in user_message.lower():

        print("\n[TOOL CALL] set_reminder")

        reminder = set_reminder(
            "2025-11-25",
            "Transfer ₹30,000 to house fund"
        )

        print("[TOOL RESULT]", reminder)

        add_reminder(
            memory,
            "2025-11-25",
            "Transfer ₹30,000 to house fund"
        )

        financial_context = {
            "reminder_confirmation": reminder
        }
    
    elif "30,000" in user_message:

        print("\n[TOOL CALL] get_account_balance")
        balances = get_account_balance()
        print("[TOOL RESULT]", balances)

        print("\n[TOOL CALL] get_upcoming_bills")
        bills = get_upcoming_bills()
        print("[TOOL RESULT]", bills)

        print("\n[TOOL CALL] get_recent_transactions")
        txns = get_recent_transactions(30)
        print("[TOOL RESULT]", txns)

        food_spend = calculate_food_delivery_spend(txns)
        reduced_food_budget = food_spend / 2

        upcoming_total = calculate_upcoming_bills_total(bills)

        remaining_after_commitments = (
            balances["checking"]
            - upcoming_total
            - 30000
        )

        print(
            f"\n[CALCULATION] Remaining after bills and savings = ₹{remaining_after_commitments}"
        )

        financial_context = {
            "balances": balances,
            "upcoming_bills_total": upcoming_total,
            "current_food_delivery_spend": food_spend,
            "reduced_food_budget": reduced_food_budget,
            "remaining_after_commitments": remaining_after_commitments,
        }

        update_savings_plan(memory, 30000)
    
    elif "food delivery" in user_message.lower():

        print("\n[TOOL CALL] get_recent_transactions")
        txns = get_recent_transactions(30)
        print("[TOOL RESULT]", txns)

        food_spend = calculate_food_delivery_spend(txns)

        print(f"\n[CALCULATION] Food delivery spend = ₹{food_spend}")

        financial_context = {
            "food_delivery_spend_last_month": food_spend
        }

        update_behavioral_note(
            memory,
            "wants_to_reduce_food_delivery",
            True
        )

    elif "save" in user_message.lower():

        print("\n[TOOL CALL] get_account_balance")
        balances = get_account_balance()
        print("[TOOL RESULT]", balances)

        print("\n[TOOL CALL] get_upcoming_bills")
        bills = get_upcoming_bills()
        print("[TOOL RESULT]", bills)

        upcoming_total = calculate_upcoming_bills_total(bills)

        financial_context = {
            "balances": balances,
            "upcoming_bills": bills,
            "upcoming_bills_total": upcoming_total,
        }


    response = call_llm(
        user_message,
        memory,
        financial_context
    )

    print("\n[ASSISTANT RESPONSE]")
    print(response)

    return response

def log_transcript(filename, role, content):

    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"\n[{role}]\n")
        f.write(content)
        f.write("\n")

def run_session(messages):

    memory = load_memory()

    transcript_file = (
        "transcript_session1.txt"
        if CURRENT_SESSION == 1
        else "transcript_session2.txt"
    )

    open(transcript_file, "w").close()

    for i, msg in enumerate(messages, start=1):

        print("\n" + "=" * 60)
        print(f"USER TURN {i}")
        print("=" * 60)

        print("\n[USER MESSAGE]")
        print(msg)

        log_transcript(
            transcript_file,
            "USER",
            msg
        )

        response = handle_message(msg, memory)

        log_transcript(
            transcript_file,
            "ASSISTANT",
            response
        )


if __name__ == "__main__":

    if CURRENT_SESSION == 1:
        run_session(SESSION_1_MESSAGES)

    else:
        run_session(SESSION_2_MESSAGES)