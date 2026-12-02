# Day 9 — Telegram, Google Sheets and Gmail

## Objective

Connect the SharePlate workflow to communication and record-keeping services, with consent and human approval.

## Integration roles

- **Telegram:** receive donation enquiries and send status notifications.
- **Google Sheets:** store authorised donation and recipient records.
- **Gmail:** send approved email notifications or summaries.

## Donation workflow

1. A donor submits a donation request through the configured channel.
2. The assistant collects required details and checks for missing information.
3. The workflow searches authorised recipient records.
4. An authorised person reviews the proposed match.
5. After approval, the system updates the record and prepares notifications.
6. The workflow records delivery status and any errors.

## Setup

Follow the configuration instructions in the source files. Store bot tokens, API keys, service-account credentials and Gmail app passwords outside the repository. Never commit secrets or private contact data.

## Test

Use sample records and test accounts. Check successful delivery, rejected approval, missing details, unavailable services and retry behaviour. Ensure a retry does not create duplicate donation records or send duplicate messages.

## Safety

Do not send messages without the required consent and approval. Do not treat a notification as proof that food was collected or distributed.
