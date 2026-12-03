
"""Day 2: SharePlate prompts, JSON extraction and Python foundations."""

import json
import os
from typing import Any

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# 1. Load API key from Day-01/.env
load_dotenv("Day-01/.env")

key = os.getenv("GROQ_API_KEY")
if not key:
    raise ValueError("GROQ_API_KEY not found. Check Day-01/.env")

# 2. Connect to Groq model
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

# 3. SharePlate facts and rules
FACTS = {
    "platform": "SharePlate connects surplus-food donors with NGOs and volunteers.",
    "required_details": [
        "food_type",
        "quantity",
        "prepared_at",
        "pickup_location",
        "available_until"
    ],
    "approval": "An authorised human verifies details and approves important actions."
}

RULES = [
    "Never invent recipient organisations or their capacity.",
    "Never certify food as safe.",
    "Ask for missing donation details.",
    "Do not claim an external action succeeded unless a connected tool confirms it."
]

SYSTEM_PROMPT = f"""You are SharePlate's donation-intake assistant.
Facts: {json.dumps(FACTS)}
Rules: {json.dumps(RULES)}
Ask concise follow-up questions and distinguish known information from unknown information."""

# 4. Few-shot intent classification
examples = [
    ("We have 20 packed meals in Kakinada until 7 PM", "donation_intake"),
    ("Find NGOs near our pickup point", "recipient_search"),
    ("Hello", "general"),
]

classifier_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "Classify the message. Return only donation_intake, recipient_search, or general."
    ),
    (
        "human",
        "Examples: " + str(examples) + "\nMessage: {message}"
    ),
])

classifier = classifier_prompt | llm | StrOutputParser()


# 5. JSON extraction prompt
json_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """Extract donation information as JSON only with exactly these keys:
food_type, quantity, unit, prepared_at, pickup_location,
available_until, missing_information.
Use null for unknown scalar values and a list for missing_information.
Never guess."""
    ),
    ("human", "{message}"),
])

json_chain = json_prompt | llm | StrOutputParser()


# 6. Classify a user message
def classify_message(message: str) -> str:
    """Return a simple intent label for a SharePlate message."""
    return classifier.invoke({"message": message}).strip().lower()


# 7. Extract and validate donation details
def extract_donation(message: str) -> dict[str, Any]:
    """Parse the model's JSON response and check its required keys."""
    raw = json_chain.invoke({"message": message})

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError("The model did not return valid JSON.") from exc

    required = {
        "food_type",
        "quantity",
        "unit",
        "prepared_at",
        "pickup_location",
        "available_until",
        "missing_information"
    }

    if not isinstance(data, dict) or set(data) != required:
        raise ValueError("Donation JSON has an unexpected structure.")

    return data


# 8. Give neutral food-category guidance
def describe_food_type(food_type: str) -> str:
    """Return a neutral category note without judging food safety."""
    notes = {
        "prepared meals": "Record preparation time and handling details for human review.",
        "packed food": "Record pack count and storage information for human review.",
        "groceries": "Record item types, quantities and expiry information for human review.",
        "bakery items": "Record item count, preparation time and storage information for human review.",
    }

    return notes.get(
        food_type.lower(),
        "Ask the donor for more details."
    )


# 9. Test the program
if __name__ == "__main__":
    message = "We have 20 packed meals available until 7 PM"

    print("Intent:", classify_message(message))

    donation_message = (
        "20 packed meals, prepared at 4 PM, "
        "pickup in Kakinada, until 7 PM"
    )

    details = extract_donation(donation_message)

    print("\nDonation Details:")
    print(json.dumps(details, indent=2))

    if details.get("food_type"):
        print("\nFood Guidance:")
        print(describe_food_type(details["food_type"]))
