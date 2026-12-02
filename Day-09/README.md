# Day 9 — Telegram, Google Sheets and Gmail

## Objective
Understand how SharePlate can connect a donation workflow to communication and record-keeping services.

## Integration roles
- **Telegram:** optional donor intake and status notifications.
- **Google Sheets:** prototype donation and recipient records.
- **Gmail:** administrator notifications and summaries.

## Workflow
1. Receive a donor request through a configured channel.
2. Collect and validate required donation details.
3. Search authorised recipient records.
4. Ask an authorised coordinator to review the proposed match.
5. After approval, update the donation record and prepare notifications.
6. Track collection and distribution only after confirmation.

## Source file scope
The Day 9 Python file currently demonstrates a validated notification data model, Telegram-ready message formatting, administrator email formatting and an approval-guarded Google Sheets append helper. It does not yet implement a live Telegram polling/webhook bot or Gmail OAuth sending flow. Those integrations require credentials, account permissions and end-to-end testing.

## Safety
Use sample records and test accounts first. Keep tokens and OAuth credentials outside GitHub. Do not send messages without required consent and approval. A notification is not proof that food was collected or distributed.
