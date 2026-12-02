"""Day 9 integration blueprint: Telegram intake, Google Sheets records and Gmail alerts.

Configure credentials and review permissions before enabling live integrations.
This file deliberately does not send messages or modify external accounts by default.
"""
import os
from datetime import datetime, timezone
from pydantic import BaseModel, Field

class DonationNotification(BaseModel):
    donation_id: str = Field(min_length=1)
    donor_name: str = Field(min_length=1)
    food_type: str
    quantity: float = Field(gt=0)
    unit: str
    pickup_location: str
    available_until: str
    admin_approved: bool = False

def format_telegram_message(donation: DonationNotification) -> str:
    """Create a Telegram-ready message; caller must review before sending."""
    return (
        f"SharePlate donation update — {donation.donation_id}\n"
        f"Food: {donation.food_type}, {donation.quantity:g} {donation.unit}\n"
        f"Pickup: {donation.pickup_location}\n"
        f"Available until: {donation.available_until}\n"
        "Please contact the authorised coordinator to confirm collection."
    )

def format_admin_email(donation: DonationNotification) -> dict:
    """Create an email subject/body for an administrator to review."""
    return {
        "subject": f"SharePlate donation requires review: {donation.donation_id}",
        "body": (
            f"Donor: {donation.donor_name}\nFood: {donation.food_type}\n"
            f"Quantity: {donation.quantity:g} {donation.unit}\n"
            f"Pickup location: {donation.pickup_location}\n"
            f"Available until: {donation.available_until}\n"
            f"Admin approved: {donation.admin_approved}\n"
            f"Prepared at (UTC): {datetime.now(timezone.utc).isoformat()}\n"
            "Verify food condition and recipient suitability before confirming collection."
        ),
    }

def append_google_sheet_row(worksheet, donation: DonationNotification) -> None:
    """Append a donation row to a pre-authorised Google Sheets worksheet."""
    if not donation.admin_approved:
        raise PermissionError("Do not write a confirmed donation before admin approval.")
    worksheet.append_row([
        donation.donation_id, donation.donor_name, donation.food_type,
        donation.quantity, donation.unit, donation.pickup_location,
        donation.available_until, "APPROVED",
    ], value_input_option="USER_ENTERED")

def main() -> None:
    print("Day 9 integration helpers are ready.")
    print("Telegram token configured:", bool(os.getenv("TELEGRAM_BOT_TOKEN")))
    print("Gmail integration requires OAuth setup and explicit send approval.")
    print("Google Sheets requires an authorised worksheet object.")
    print("No external messages are sent by this demonstration.")

if __name__ == "__main__":
    main()
