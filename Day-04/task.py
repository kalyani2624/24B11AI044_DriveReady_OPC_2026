
"""Day 4: SharePlate Agent with Tools and CSV Storage."""

import os
import csv
import uuid
from datetime import datetime, timezone
from typing import Literal

from dotenv import load_dotenv
from pydantic import BaseModel, Field, ValidationError

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_groq import ChatGroq


# 1. Load API key
load_dotenv("Day-01/.env")

if not os.getenv("GROQ_API_KEY"):
    raise ValueError("GROQ_API_KEY is missing from .env")


# 2. CSV file setup
CSV_FILE = "Day-04/donations.csv"

HEADERS = [
    "donation_id",
    "donor_name",
    "food_type",
    "quantity",
    "unit",
    "location",
    "available_until",
    "created_at_utc"
]

if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=HEADERS)
        writer.writeheader()


# 3. Pydantic Donation Model
class DonationRecord(BaseModel):
    donor_name: str = Field(min_length=1, max_length=100)

    food_type: Literal[
        "prepared meals",
        "packed food",
        "groceries",
        "bakery items"
    ]

    quantity: float = Field(gt=0)

    unit: Literal["meals", "kg", "packs", "boxes"]

    location: str = Field(min_length=2, max_length=150)

    available_until: str = Field(min_length=3, max_length=80)


# 4. Register Donation Tool
@tool
def register_donation(
    donor_name: str,
    food_type: str,
    quantity: float,
    unit: str,
    location: str,
    available_until: str,
    donor_consent: bool
) -> str:
    """Validate and save donation after explicit donor consent."""

    if donor_consent is not True:
        return "Not saved. Donor permission is required."

    try:
        record = DonationRecord(
            donor_name=donor_name.strip(),
            food_type=food_type.lower().strip(),
            quantity=quantity,
            unit=unit.lower().strip(),
            location=location.strip(),
            available_until=available_until.strip()
        )

        donation_id = str(uuid.uuid4())[:8].upper()

        with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=HEADERS)

            writer.writerow({
                "donation_id": donation_id,
                "donor_name": record.donor_name,
                "food_type": record.food_type,
                "quantity": record.quantity,
                "unit": record.unit,
                "location": record.location,
                "available_until": record.available_until,
                "created_at_utc": datetime.now(timezone.utc).isoformat()
            })

        return f"Donation {donation_id} recorded successfully in CSV."

    except ValidationError as error:
        return f"Validation failed: {error}"

    except Exception as error:
        return f"Could not save record: {type(error).__name__}"


# 5. List Donation Records Tool
@tool
def list_donation_records() -> str:
    """Read existing donation records from the local CSV file."""

    try:
        with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
            rows = list(csv.DictReader(file))

        if not rows:
            return "No donation records are currently present."

        return "\n".join(
            f"{r['donation_id']} | {r['food_type']} | "
            f"{r['quantity']} {r['unit']} | {r['location']} | "
            f"Available until {r['available_until']}"
            for r in rows[-10:]
        )

    except Exception as error:
        return f"Could not read records: {type(error).__name__}"


# 6. System Prompt
SYSTEM_PROMPT = """
You are SharePlate AI, a food donation assistant.

Collect:
- Donor name
- Food type
- Quantity
- Unit
- Location
- Available-until time

Rules:
1. Ask for all missing information.
2. Summarize all donation details before saving.
3. Ask the donor for explicit consent.
4. Call register_donation only after the donor
   confirms the complete summary.
5. Never treat incomplete information as consent.
6. Never save without consent.
7. Never certify food safety.
8. Never invent NGO availability or capacity.
9. Never claim collection is confirmed.
"""

# 7. Create AI Agent
model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_retries=3
)

agent = create_agent(
    model=model,
    tools=[
        register_donation,
        list_donation_records
    ],
    system_prompt=SYSTEM_PROMPT
)


# 8. Chat Interface
def run_chat():
    history = []

    print("\n===== SharePlate AI Agent =====")
    print("Type 'exit' to stop.")
    print("Type 'reset' to clear conversation.")

    while True:
        question = input("\nYou: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Chat ended.")
            break

        if question.lower() == "reset":
            history.clear()
            print("Conversation reset.")
            continue

        if not question:
            print("Please enter a message.")
            continue

        try:
            result = agent.invoke({
                "messages": history + [
                    {"role": "user", "content": question}
                ]
            })

            history = result["messages"][-16:]

            print("\nSharePlate AI:",
                  result["messages"][-1].content)

        except Exception as error:
            print("Request failed:", type(error).__name__)


if __name__ == "__main__":
    run_chat()
