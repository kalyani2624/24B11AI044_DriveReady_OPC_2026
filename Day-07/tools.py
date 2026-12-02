"""SharePlate donation record helpers for the human-approval workflow."""
import csv
from pathlib import Path

DONATION_TYPES = {"prepared meals", "packed food", "groceries", "bakery items"}
DATA_FILE = Path(__file__).parent / "data" / "donations.csv"


def parse_donation(message: str) -> dict:
    """Parse: donor name, food type, quantity, location, available-until."""
    parts = [part.strip() for part in message.split(",")]
    if len(parts) != 5:
        raise ValueError("Use: donor name, food type, quantity, location, available-until")
    donor, food_type, quantity_text, location, available_until = parts
    food_type = food_type.lower()
    try:
        quantity = float(quantity_text)
    except ValueError as error:
        raise ValueError("Quantity must be a positive number.") from error
    if not donor or food_type not in DONATION_TYPES or quantity <= 0 or not location or not available_until:
        raise ValueError("Check donor, supported food type, positive quantity, location and availability time.")
    return {
        "donor": donor,
        "food_type": food_type,
        "quantity": quantity,
        "location": location,
        "available_until": available_until,
    }


def save_donation(donation: dict) -> None:
    """Append an approved donation record to the local CSV file."""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    fields = ["donor", "food_type", "quantity", "location", "available_until"]
    new_file = not DATA_FILE.exists() or DATA_FILE.stat().st_size == 0
    with DATA_FILE.open("a", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=fields)
        if new_file:
            writer.writeheader()
        writer.writerow({key: donation[key] for key in fields})
