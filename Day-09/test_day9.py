
from task import (
    DonationNotification,
    format_telegram_message,
    format_admin_email,
    append_google_sheet_row
)

donation = DonationNotification(
    donation_id="SP-001",
    donor_name="ABC Store",
    food_type="Packed Food",
    quantity=30,
    unit="packs",
    pickup_location="Kakinada",
    available_until="8 PM",
    admin_approved=False
)

# Test Telegram message formatting
print("TELEGRAM:")
print(format_telegram_message(donation))

# Test Gmail email formatting
print("\nGMAIL:")
print(format_admin_email(donation))

# Test approval protection
print("\nGOOGLE SHEETS:")
try:
    append_google_sheet_row(None, donation)
except PermissionError as e:
    print("PASS:", e)
approved_donation = donation.model_copy(
    update={"admin_approved": True}
)

print("\nAPPROVED DONATION:")
print(format_admin_email(approved_donation))

print("Approval status:", approved_donation.admin_approved)