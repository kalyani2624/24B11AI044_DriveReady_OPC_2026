"""Day 4: SharePlate tools, Pydantic validation and Google Sheets."""
import os
import uuid
from datetime import datetime, timezone
from typing import Literal

import gspread
from google.colab import auth, userdata
from google.auth import default
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_groq import ChatGroq
from pydantic import BaseModel, Field, ValidationError

MODEL_ID = "openai/gpt-oss-20b"
SHEET_NAME = "SharePlate Donation Records"
HEADERS = [
    "donation_id", "donor_name", "food_type", "quantity", "unit",
    "location", "available_until", "created_at_utc",
]

api_key = userdata.get("GROQ_API_KEY")
if not api_key:
    raise ValueError("Add GROQ_API_KEY in Colab Secrets and enable notebook access.")
os.environ["GROQ_API_KEY"] = api_key

auth.authenticate_user()
credentials, _ = default()
client = gspread.authorize(credentials)

try:
    workbook = client.open(SHEET_NAME)
except gspread.SpreadsheetNotFound:
    workbook = client.create(SHEET_NAME)

try:
    worksheet = workbook.worksheet("Donations")
except gspread.WorksheetNotFound:
    worksheet = workbook.add_worksheet(title="Donations", rows=1000, cols=len(HEADERS))

if not worksheet.row_values(1):
    worksheet.update("A1", [HEADERS])
elif worksheet.row_values(1) != HEADERS:
    raise ValueError("The Donations worksheet headers do not match the expected schema.")

class DonationRecord(BaseModel):
    """Required, validated fields for a food donation record."""
    donor_name: str = Field(min_length=1, max_length=100)
    food_type: Literal["prepared meals", "packed food", "groceries", "bakery items"]
    quantity: float = Field(gt=0)
    unit: Literal["meals", "kg", "packs", "boxes"]
    location: str = Field(min_length=2, max_length=150)
    available_until: str = Field(min_length=3, max_length=80)

@tool
def register_donation(
    donor_name: str,
    food_type: str,
    quantity: float,
    unit: str,
    location: str,
    available_until: str,
    donor_consent: bool,
) -> str:
    """Validate and record a donation after the donor agrees to store the details.

    Args:
        donor_name: Name of the donor or organisation.
        food_type: prepared meals, packed food, groceries, or bakery items.
        quantity: Positive quantity offered.
        unit: meals, kg, packs, or boxes.
        location: Collection location or area.
        available_until: Time until which the donor says the food is available.
        donor_consent: True only after the donor explicitly agrees to record the details.
    """
    if donor_consent is not True:
        return "Not saved. Ask the donor for permission before recording the details."
    try:
        record = DonationRecord(
            donor_name=donor_name,
            food_type=food_type.lower().strip(),
            quantity=quantity,
            unit=unit.lower().strip(),
            location=location,
            available_until=available_until,
        )
        donation_id = str(uuid.uuid4())[:8].upper()
        worksheet.append_row([
            donation_id, record.donor_name, record.food_type, record.quantity,
            record.unit, record.location, record.available_until,
            datetime.now(timezone.utc).isoformat(),
        ], value_input_option="USER_ENTERED")
        return f"Donation {donation_id} recorded successfully."
    except ValidationError as error:
        return f"Validation failed: {error}"
    except Exception as error:
        return f"Could not confirm the record was saved ({type(error).__name__}). Ask staff to check the sheet."

@tool
def list_donation_records() -> str:
    """List donation records already present in the SharePlate Donations worksheet."""
    try:
        rows = worksheet.get_all_records()
        if not rows:
            return "No donation records are currently present."
        return "\n".join(
            f"{r.get('donation_id')} | {r.get('food_type')} | {r.get('quantity')} "
            f"{r.get('unit')} | {r.get('location')} | available until {r.get('available_until')}"
            for r in rows[-10:]
        )
    except Exception as error:
        return f"Could not read the donation sheet ({type(error).__name__})."

SYSTEM_PROMPT = """You are SharePlate AI, a food-donation coordination assistant.
Collect donor name, food type, quantity, unit, location and available-until time.
Ask for missing details. Before recording, ask for explicit permission.
Use register_donation only after permission is clearly given.
Use list_donation_records only to report records actually in the sheet.
Never claim food is safe, never certify suitability, and never claim an NGO has capacity
unless verified by an authorised person using current records. Be concise and truthful."""

model = ChatGroq(model=MODEL_ID, temperature=0.2, max_retries=3)
agent = create_agent(model=model, tools=[register_donation, list_donation_records],
                     system_prompt=SYSTEM_PROMPT)

def run_chat() -> None:
    """Start a simple SharePlate donation assistant session."""
    history = []
    print("SharePlate AI — Day 4. Type 'exit' to stop or 'reset' to clear memory.")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"exit", "quit"}:
            break
        if question.lower() == "reset":
            history.clear()
            print("Conversation reset.")
            continue
        if not question:
            continue
        try:
            result = agent.invoke({"messages": history + [{"role": "user", "content": question}]})
            history = result["messages"][-16:]
            print("\nSharePlate AI:", result["messages"][-1].content)
        except Exception as error:
            print(f"Request failed: {type(error).__name__}. Check API and Google Sheets access.")

if __name__ == "__main__":
    run_chat()
