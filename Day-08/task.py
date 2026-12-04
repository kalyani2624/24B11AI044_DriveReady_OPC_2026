
import csv
from pathlib import Path
from typing import TypedDict, Literal

from langgraph.graph import StateGraph, START, END


BASE_DIR = Path(__file__).parent
DONATIONS_FILE = BASE_DIR / "donations.csv"
RECIPIENTS_FILE = BASE_DIR / "recipients.csv"


# Shared State
class SharePlateState(TypedDict):
    request: str
    route: str
    reply: str
    donation: dict
    approved: bool


# Donation Intake Specialist
def donation_intake(state: SharePlateState):
    text = state["request"]

    # Expected format:
    # Donor, food type, quantity, location, available until
    parts = [p.strip() for p in text.split(",")]

    if len(parts) != 5:
        return {
            "reply": (
                "Please enter: Donor, food type, quantity, "
                "location, available until."
            )
        }

    donor, food_type, quantity, location, available_until = parts

    allowed_types = {
        "prepared meals", "packed food",
        "groceries", "bakery items"
    }

    try:
        quantity = float(quantity)
    except ValueError:
        return {"reply": "Quantity must be a number."}

    if not donor or not location or not available_until:
        return {"reply": "Required details are missing."}

    if food_type.lower() not in allowed_types or quantity <= 0:
        return {"reply": "Invalid food type or quantity."}

    donation = {
        "donor": donor,
        "food_type": food_type.lower(),
        "quantity": quantity,
        "location": location,
        "available_until": available_until
    }

    return {
        "donation": donation,
        "reply": "Donation details collected and validated."
    }


# Recipient Matching Specialist
def recipient_matching(state: SharePlateState):
    if not RECIPIENTS_FILE.exists():
        return {
            "reply": "No authorised recipient directory is available. "
                     "Cannot confirm a recipient match."
        }

    matches = []
    with open(RECIPIENTS_FILE, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if state["request"].lower() in row["location"].lower():
                matches.append(row)

    if not matches:
        return {"reply": "No matching recipient found in authorised records."}

    return {
        "reply": "Potential recipients from authorised records:\n" +
                 "\n".join(str(m) for m in matches)
    }


# FAQ Specialist
def faq_specialist(state: SharePlateState):
    question = state["request"].lower()

    if "approval" in question:
        answer = (
            "SharePlate collects donation details, validates them, "
            "and requires authorised human approval before approved "
            "actions proceed."
        )
    else:
        answer = "No approved FAQ information is available for this question."

    return {"reply": answer}


# Donation Operations Specialist
def donation_operations(state: SharePlateState):
    if not state.get("approved"):
        return {"reply": "Operation rejected. No donation record updated."}

    donation = state.get("donation", {})

    if not donation:
        return {"reply": "No validated donation details available."}

    file_exists = DONATIONS_FILE.exists()

    with open(DONATIONS_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(donation.keys()))

        if not file_exists:
            writer.writeheader()

        writer.writerow(donation)

    return {"reply": "Approved donation record saved successfully."}


# Supervisor
def supervisor(state: SharePlateState):
    request = state["request"].lower()

    if "find" in request or "ngo" in request or "recipient" in request:
        route = "recipient"
    elif "approval" in request or "shareplate" in request:
        route = "faq"
    elif "operation" in request or "save approved" in request:
        route = "operations"
    else:
        route = "donation"

    print(f"\nSupervisor routed request to: {route}")
    return {"route": route}


def route_request(state: SharePlateState) -> Literal[
    "donation", "recipient", "faq", "operations"
]:
    return state["route"]


# Build workflow
workflow = StateGraph(SharePlateState)

workflow.add_node("supervisor", supervisor)
workflow.add_node("donation", donation_intake)
workflow.add_node("recipient", recipient_matching)
workflow.add_node("faq", faq_specialist)
workflow.add_node("operations", donation_operations)

workflow.add_edge(START, "supervisor")

workflow.add_conditional_edges(
    "supervisor",
    route_request,
    {
        "donation": "donation",
        "recipient": "recipient",
        "faq": "faq",
        "operations": "operations"
    }
)

workflow.add_edge("donation", END)
workflow.add_edge("recipient", END)
workflow.add_edge("faq", END)
workflow.add_edge("operations", END)

app = workflow.compile()


# Run application
def main():
    print("===== SharePlate Day 8 =====")

    while True:
        request = input("\nEnter request (exit to stop): ").strip()

        if request.lower() == "exit":
            break

        result = app.invoke({
            "request": request,
            "route": "",
            "reply": "",
            "donation": {},
            "approved": False
        })

        print("\nAgent:", result["reply"])

        # Human approval before saving a donation
        if result["route"] == "donation" and result.get("donation"):
            decision = input("\nAdmin approval (yes/no): ").strip().lower()

            if decision in ("yes", "y"):
                saved = app.invoke({
                    "request": "save approved donation",
                    "route": "",
                    "reply": "",
                    "donation": result["donation"],
                    "approved": True
                })
                print("Operations:", saved["reply"])
            else:
                print("Operations: Rejected. No record saved.")


if __name__ == "__main__":
    main()
