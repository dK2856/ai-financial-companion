# AI Engineer Assignment Writeup

## 1. Memory: What did you store after Session 1, and what did you deliberately not store? Why?

I stored only durable user context that would remain relevant across sessions:
- the user's long-term house down payment goal
- the ₹30,000 monthly house-fund transfer commitment
- the user's intention to reduce food delivery spending
- reminder metadata for the scheduled transfer

I deliberately did not store:
- account balances
- recent transactions
- upcoming bills
- spending totals

Those are dynamic financial states that can change between sessions. Instead of relying on potentially stale memory, the agent always retrieves fresh financial data using tools during each session.

This separation between persistent memory and dynamic tool data was intentional to maintain accuracy and demonstrate proper memory vs tool discipline.

---

## 2. Tools vs. LLM: Name one decision in your code you gave to the LLM, and one you kept as code. Why each?

I used deterministic Python code for calculations and financial aggregation tasks, such as:
- summing food delivery spending
- calculating upcoming bill totals
- determining remaining balance after commitments

These are deterministic operations and do not require probabilistic reasoning from an LLM.

I used the LLM for contextual financial judgment and conversational reasoning, such as evaluating whether purchasing the MacBook aligned with the user's previously committed savings goal and current financial obligations.

This separation improves reliability, reduces hallucination risk, and keeps the system architecture more predictable.

---

## 3. AI usage: Which parts did you generate with AI? Give one specific example where the AI suggested something and you rejected it — what did it suggest, and why was it wrong?

I used AI assistance while brainstorming architecture, refining prompts, and reviewing implementation tradeoffs.

One suggestion I explicitly rejected was using a full agent framework with autonomous tool selection and conversational memory storage. I rejected this because the assignment explicitly asked for custom orchestration logic and emphasized disciplined memory usage.

Instead, I implemented:
- deterministic tool routing in Python
- selective structured memory persistence
- explicit separation between memory and dynamic financial data

This resulted in a simpler and more transparent system.

---

## 4. One week more: If you had another week, what one thing would you redesign, and why?

I would redesign the memory layer into a more structured semantic memory system with memory prioritization and retrieval scoring.

Currently, the memory layer stores a small amount of structured JSON state, which works well for this assignment. With more time, I would introduce:
- memory salience scoring
- temporal decay for stale preferences
- semantic retrieval for larger user histories
- better distinction between short-term and long-term financial preferences

This would improve scalability for longer-running financial assistant interactions while still preserving tool vs memory discipline.