# Day 6 — SharePlate AI: Multi-Agent Orchestration with LangGraph

This is our SharePlate-focused adaptation of the 28 November class. It demonstrates an intent classifier, specialist nodes, conditional edges, and shared graph state.

## Graph design

- Classifier node: LLM returns one of three structured intents: recipient directory, faq, or other.
- Recipients specialist: searches the local recipient directory CSV using deterministic Python filters.
- FAQ specialist: answers from the approved reference facts included in the source.
- General specialist: handles greetings and general food-donation questions.
- Shared state: passes message, intent, reply, source list, and recipient directory matches.
- Conditional edges: choose the correct specialist node and finish at END.

The graph uses one model with separate specialist responsibilities. It is a foundational routed multi-specialist graph, not a fully autonomous multi-agent company.

## Run in VS Code

1. Install Python 3.10 or newer and open this repository in VS Code.
2. Create and activate a virtual environment.
3. Run `pip install -r requirements.txt`.
4. Set the GROQ_API_KEY environment variable. Never commit the key.
5. Keep recipient directory_template.csv in the same folder as task.py.
6. Run `python task.py`.

## Recipients data

Add only authorised SharePlate records to recipient directory_template.csv. Only rows with status AVAILABLE are returned. The supplied file contains headers only, not fake recipient capacity.

## Test

Use test.csv to check routing, recipient capacity filtering, policy answers, and fallback behaviour. Check both the intent and the content of each answer.

## Limitations

- Recipients comes from a local CSV, not Google Sheets or a live dealer system.
- FAQ facts are demonstration references, not an official SharePlate policy.
- No payment, messaging, collection, or persistent donor memory is connected.
- All recipient capacity, price, warranty, legal, and donation-condition details require authorised verification.

## OPC submission files

- task.py — Python source.
- README.md — implementation guide.
- recipient directory_template.csv — recipient directory input template.
- test.csv — routing test prompts.
