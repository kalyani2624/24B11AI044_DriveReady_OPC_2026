# SharePlate — Development Roadmap

This roadmap describes a proposed SharePlate product build. The daily learning folders are separate practical exercises.

## Phase 1 — Core intake
- Define the donation schema.
- Build a conversational intake assistant.
- Ask for missing fields.
- Validate values with Python and Pydantic.
- Test normal, incomplete and invalid requests.

**Deliverable:** validated donation-intake prototype.

## Phase 2 — Records and recipient directory
- Create sample donation and recipient datasets.
- Connect a controlled Google Sheet or database.
- Filter recipients by location, accepted food types, stated capacity and availability.
- Show record freshness and source.
- Return no match when reliable records are unavailable.

**Deliverable:** traceable candidate-recipient search.

## Phase 3 — Knowledge and memory
- Prepare approved FAQs and operating guidance.
- Chunk documents, create embeddings and store them in ChromaDB.
- Retrieve relevant evidence using RAG.
- Keep conversation memory isolated by request/thread.
- Test unknown questions and source references.

**Deliverable:** SharePlate knowledge assistant.

## Phase 4 — Workflow and human approval
- Route intake, recipient search and FAQ requests.
- Model workflow state using LangGraph.
- Add pause/resume approval for consequential actions.
- Save records only after approval.
- Log decisions and failures.

**Deliverable:** controlled donation workflow.

## Phase 5 — Messaging integrations
- Configure Telegram for an approved test bot.
- Connect Google Sheets or a database.
- Configure Gmail OAuth for administrator notifications.
- Add consent, retries, duplicate prevention and delivery logging.
- Keep external sends behind review during the pilot.

**Deliverable:** tested integration prototype.

## Phase 6 — Pilot readiness
- Add authentication and role-based access.
- Use a persistent database and backups.
- Add monitoring, audit logs and retention controls.
- Test stale data, unavailable services, invalid inputs and interrupted workflows.
- Pilot with a small set of consenting donors and recipient partners.

**Deliverable:** limited, supervised pilot.

## Release gates
Do not use the system for real distribution until recipient records are authorised and current, food safety checks are performed by responsible people, approval gates work, personal data is protected, and end-to-end tests and manual fallbacks are in place.
