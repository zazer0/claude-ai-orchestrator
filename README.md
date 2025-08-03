# Claude.ai Orchestrator

- todo: implement

MVP Summary:
- A minimal proof-of-concept script which proxies LLM requests through an Anthropic Chat plan.
- Should create a standalone script which can achieve my goal.

## Quickstart

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Export your Anthropic API key:
   ```bash
   export ANTHROPIC_API_KEY="sk-ant-..."
   ```
3. Run the proxy server:
   ```bash
   python proxy.py
   ```
4. Make a test request:
   ```bash
   curl -X POST http://localhost:8000/v1/chat/completions \
     -H "Content-Type: application/json" \
     -d '{"model":"claude-3-haiku-20240307","max_tokens":16,"messages":[{"role":"user","content":"Hello"}]}'
   ```
Context:
- To understand how to write it, see this VERIFIED WORKING GH project repo - https://github.com/st1vms/unofficial-claude-api

MVP+ Summary:
- Long-term, we want to enable multiple chat sessions to be spawned in parallel.
- This would require specifying a "template variable placeholder" on chat create.
- The possible values for this variable would also be specified by the user on create.
- One distinct session should be spawned, for each possible value for the variable.

Long-Term Goals:
- Ultimately, we also need the user to be able to send "follow-ups" to each session.
- This is more complex, as it would require parsing the "state" of each chat based on the final assistant message.
- Then, if multiple chats have the same state (e.g, "wrote essay first draft"), they should be visually grouped.
- User should be able to send the same "follow-up message" to all chats in the same state, with a single text box submit.
- However, chats in distinct/unique states, should NOT be grouped - the user should be able to reply to those individually by default.

Final CRUCIAL INFO:
- NOTE: we should NOT IMPLEMENT LONGTERM NOR MVP+ goals just yet.
- The aim is to complete the MVP with a user-friendly UI that has the backend working for the PoC.
- The UI should be similar to a typical LLM chat interface, and friendly and intuitive.
