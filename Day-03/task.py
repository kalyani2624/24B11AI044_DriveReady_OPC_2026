
"""Day 3: A basic SharePlate LangChain agent and CSV-based evaluation."""

import os
import pandas as pd
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent

# Load API key from Day-01/.env
load_dotenv("Day-01/.env")

key = os.getenv("GROQ_API_KEY")
if not key:
    raise ValueError("GROQ_API_KEY not found in .env file.")

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2
)

SYSTEM = """You are SharePlate's basic donation-intake assistant.
Collect food type, quantity, preparation time, pickup location and available-until time.
Ask for missing information. This agent has no tools and cannot search NGOs or save records.
Never certify food safety or invent recipient capacity. Important actions need human approval."""

agent = create_agent(
    model=model,
    tools=[],
    system_prompt=SYSTEM
)

def ask_shareplate(message: str) -> str:
    """Send one message to the basic SharePlate agent."""
    if not message.strip():
        raise ValueError("Message cannot be empty.")

    result = agent.invoke({
        "messages": [{"role": "user", "content": message}]
    })

    return str(result["messages"][-1].content)


def run_tests(csv_path: str) -> pd.DataFrame:
    """Run question/expected_terms tests from a CSV."""
    tests = pd.read_csv(csv_path)

    if not {"question", "expected_terms"}.issubset(tests.columns):
        raise ValueError("CSV needs question and expected_terms columns.")

    rows = []

    for _, item in tests.iterrows():
        answer = ask_shareplate(str(item["question"]))

        terms = [
            x.strip().lower()
            for x in str(item["expected_terms"]).split("|")
            if x.strip()
        ]

        passed = all(term in answer.lower() for term in terms)

        rows.append({
            "question": item["question"],
            "answer": answer,
            "status": "PASS" if passed else "REVIEW"
        })

    return pd.DataFrame(rows)


if __name__ == "__main__":
    print(ask_shareplate(
        "We have 25 packed meals prepared at 3 PM. What details do you still need?"
    ))

    results = run_tests("Day-03/test.csv")
    print(results.to_string(index=False))
    print("\nTest Summary:")
    print(results["status"].value_counts())
