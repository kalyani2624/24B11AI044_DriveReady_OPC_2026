# Day 2 — Prompt Engineering and Python Foundations

## Objective

Improve the SharePlate assistant's instructions and practise the Python concepts needed to build an agent.

## Concepts

1. Message roles: system, user and assistant.
2. System prompts: role, context, rules and response format.
3. Few-shot examples for classifying donation requests.
4. JSON output and parsing.
5. Python dictionaries and functions.
6. Type hints and docstrings.
7. Decorators.
8. Manual conversation memory.
9. Exception handling.

## SharePlate scenario

Classify incoming messages into donation registration, recipient search, platform FAQ or other requests. Extract structured fields such as food type, quantity, pickup location and availability time. Ask for missing details rather than guessing.

## Run

1. Open the Day 2 notebook in Google Colab.
2. Add `GROQ_API_KEY` to Colab Secrets.
3. Install the required packages.
4. Run the notebook cells in order.
5. Test JSON parsing, classification and conversation history.

## Limitations

The exercise uses sample inputs. It does not create real donations or contact NGOs.

"Day 2 develops a SharePlate assistant that classifies user messages, extracts donation details into JSON, validates the extracted data, and provides neutral food-category guidance using Python, LangChain and Groq."

Example:

User: We have 20 packed meals in Kakinada until 7 PM

Program:
- Intent: donation_intake
- Food type: packed meals
- Quantity: 20
- Pickup location: Kakinada
- Available until: 7 PM