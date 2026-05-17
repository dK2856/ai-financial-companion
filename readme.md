# AI Finance Companion

A lightweight conversational finance assistant built for the AI Engineer assignment.

The agent maintains persistent memory across sessions, uses tools for fresh financial data, and provides contextual financial guidance while keeping deterministic logic outside the LLM.

---

## Key Design Goals

- Persistent cross-session memory
- Clear separation between memory and dynamic financial state
- Deterministic orchestration without agent frameworks
- Minimal and transparent architecture
- LLM used only for reasoning and conversational judgment

---

## Architecture Overview

### Memory Layer
The system persists durable user context to `memory.json`, including:
- savings commitments
- long-term financial goals
- behavioral preferences
- reminders

Dynamic financial information is intentionally **not stored**:
- balances
- transactions
- upcoming bills

These are always fetched fresh via tools to avoid stale state.

---

## Tool vs Memory Discipline

The agent distinguishes between:
- **Memory** → durable user intent and preferences
- **Tools** → changing financial state

For example, during Session 2 the agent remembers the user's ₹30,000 house-fund commitment, but still retrieves fresh balances and upcoming bills before evaluating the MacBook purchase.

---

## LLM Usage

The LLM is responsible for:
- contextual reasoning
- conversational responses
- financial tradeoff analysis

Deterministic operations are handled in Python:
- transaction aggregation
- bill calculations
- savings feasibility checks
- routing logic

---

## Tech Stack

- Python
- Groq API (Llama 3.3 70B)
- JSON persistent memory
- Deterministic orchestration layer

---

## Project Structure

```text
.
├── agent.py
├── memory.py
├── prompts.py
├── tools.py
├── sessions.md
├── memory.json
├── transcript_session1.txt
├── transcript_session2.txt
├── writeup.md
└── requirements.txt