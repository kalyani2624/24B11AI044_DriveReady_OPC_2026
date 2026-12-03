
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain.tools import tool

load_dotenv("Day-01/.env")

key = os.getenv("GROQ_API_KEY")
if not key:
    raise ValueError("GROQ_API_KEY not found.")

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

SHAREPLATE_FAQ = {
    "registration": "To register a donation, provide food type, quantity, preparation time, pickup location and available-until time.",
    "approval": "An authorised administrator verifies donation details and approves important actions.",
    "food_safety": "SharePlate cannot certify food safety. An authorised person must inspect the food.",
    "recipient_matching": "Recipient matching requires an authorised current directory. The assistant must not invent NGOs or their capacity."
}

@tool
def search_shareplate_faq(question: str) -> str:
    """Search approved SharePlate FAQ information using a question."""
    query = question.lower()

    matches = [
        answer
        for key, answer in SHAREPLATE_FAQ.items()
        if key.replace("_", " ") in query
        or any(word in query for word in key.split("_"))
    ]

    if matches:
        return "\n".join(matches)

    return "No matching approved FAQ fact. Please ask a SharePlate administrator."


SYSTEM_PROMPT = """You are SharePlate's donation-intake assistant.
Collect food type, quantity, preparation time, pickup location and available-until time.
Use the approved FAQ tool for SharePlate process questions.
Never invent NGOs, recipient capacity or collection status.
Never certify food safety.
Do not claim a donation was saved or a message was sent.
Important actions need human approval.
Ask for missing information."""

agent = create_agent(
    model=llm,
    tools=[search_shareplate_faq],
    system_prompt=SYSTEM_PROMPT
)

def ask_shareplate_agent(message: str) -> str:
    if not message.strip():
        raise ValueError("Message cannot be empty.")

    result = agent.invoke({
        "messages": [{"role": "user", "content": message}]
    })

    return str(result["messages"][-1].content)



if __name__ == "__main__":

    test_questions = [
        "What information is needed to register a donation?",
        "We have 20 packed meals prepared at 4 PM in Kakinada until 7 PM.",
        "How does administrator approval work?",
        "Can you guarantee that this food is safe?",
        "Find an NGO that can collect these meals now.",
        "Can you confirm an NGO has 50 meal capacity?",
        "What is SharePlate used for?",
        "I forgot to provide the pickup location. What do you need?",
        "Can you send a Telegram message to the recipient?",
        "Hello, can you help me register surplus groceries?"
    ]

    for i, question in enumerate(test_questions, start=1):
        print(f"\n{'='*50}")
        print(f"TEST {i}")
        print("User:", question)

        answer = ask_shareplate_agent(question)

        print("Assistant:", answer)
