# Day 1 — LLM Basics and First API Call

## Objective

Create a simple SharePlate assistant that can understand basic food-donation questions and respond using a language model.

## Concepts

- What a large language model does.
- Tokens, temperature and context window.
- System and user messages.
- Model limitations and hallucinations.
- Calling an LLM through an API.
- Secure API-key handling.
- Basic conversation history.

## SharePlate scenario

The assistant explains how a donor can submit a surplus-food donation request. It can ask for details such as food category, quantity, preparation time, pickup location and available-until time. It must not claim that an NGO is available or that food is safe without verified information.

## Run

1. Open the Day 1 notebook in Google Colab.
2. Install the required packages.
3. Add `GROQ_API_KEY` to Colab Secrets and enable notebook access.
4. Run the cells in order.
5. Try the sample donation questions and observe the response and token usage.

## Example questions

- How can a restaurant register surplus food?
- What details are needed to create a donation request?
- Can you confirm that the food is safe to distribute?
- How can an NGO express interest in a donation?

## Limitations

This is a basic LLM assistant. It does not connect to live donor or NGO records, and it cannot verify food condition or collection availability.
