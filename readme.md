# AI Finance Companion Assignment

A lightweight AI finance assistant that:
- remembers user financial goals across sessions
- uses tools for fresh financial data
- persists memory to disk
- provides contextual financial guidance

## Architecture

The system uses:
- deterministic Python orchestration
- JSON-based persistent memory
- LLM only for conversational reasoning
- tools for dynamic financial data

## Design Principles

### Memory vs Tool Discipline

Persistent memory stores:
- savings goals
- user commitments
- behavioral preferences
- reminders

Dynamic financial state is NOT stored:
- balances
- transactions
- upcoming bills

These are always fetched fresh via tools.

## Files

```text
agent.py
memory.py
prompts.py
memory.json
tools.py