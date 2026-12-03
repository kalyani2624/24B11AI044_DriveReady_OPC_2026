# Day 3 — First AI Agent

## Objective

Build a basic SharePlate agent and understand how an agent differs from a normal chatbot.

## Concepts

- Chatbot versus agent.
- Agent components: model, instructions, tools and memory.
- ReAct loop: reason, act, observe and repeat.
- LangChain agent creation.
- Conversation history.
- Testing and reviewing agent responses.

## SharePlate scenario

The assistant helps a donor understand the donation process, collects the information needed for a donation request and answers general platform questions. This first exercise does not connect external tools or live recipient records.

## Run

1. Open the Day 3 notebook in Google Colab.
2. Configure the selected model provider and API key.
3. Install the required packages.
4. Run the agent and test the scenarios in `test.csv`.
5. Review the complete responses, not only keyword matches.

## Evaluation

Check whether the agent asks for missing donation details, avoids inventing NGO availability and escalates food-safety questions for human verification.

## Important limitations:
- NGO directory connect cheyyaledhu.
- Donation database lo save cheyyaledhu.
- Telegram messaging implement cheyyaledhu.
- Food safety certification cheyyaledhu.
- Day 3 task.py and notebook implementations different.