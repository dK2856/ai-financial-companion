import json
import os

MEMORY_FILE = "memory.json"


DEFAULT_MEMORY = {
    "financial_goal": {
        "goal": "House down payment",
        "target_amount": 1500000,
        "timeline_months": 24,
    },
    "active_savings_plan": {},
    "behavioral_notes": {},
    "reminders": []
}


def load_memory():
    """Load memory from disk."""

    if not os.path.exists(MEMORY_FILE):
        save_memory(DEFAULT_MEMORY)
        return DEFAULT_MEMORY

    try:
        with open(MEMORY_FILE, "r") as f:
            content = f.read().strip()

            if not content:
                save_memory(DEFAULT_MEMORY)
                return DEFAULT_MEMORY

            memory = json.loads(content)

    except (json.JSONDecodeError, FileNotFoundError):
        save_memory(DEFAULT_MEMORY)
        return DEFAULT_MEMORY

    print("\n[MEMORY READ]")
    print(json.dumps(memory, indent=2))

    return memory


def save_memory(memory: dict):
    """Persist memory to disk."""

    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)

    print("\n[MEMORY WRITE]")
    print(json.dumps(memory, indent=2))


def update_savings_plan(memory: dict, amount: int):
    """Store user's committed savings plan."""

    memory["active_savings_plan"] = {
        "monthly_transfer": amount,
        "created_at": "2025-11-03"
    }

    save_memory(memory)


def update_behavioral_note(memory: dict, key: str, value):
    """Store durable behavioral insights."""

    memory["behavioral_notes"][key] = value

    save_memory(memory)


def add_reminder(memory: dict, date: str, content: str):
    """Persist reminder metadata."""

    memory["reminders"].append({
        "date": date,
        "content": content
    })

    save_memory(memory)