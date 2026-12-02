# SharePlate — Development Roadmap
This is a proposed product roadmap, separate from the trainer's daily curriculum.

## Phase 0 — Learning foundation (Days 1–3)
- LLM chatbot, prompts, JSON, Python foundations and first agent.
- Test donation-related questions with synthetic examples.
- Record unsupported answers and improve the system prompt.

## Phase 1 — Workflow discovery
- Interview donors, NGOs and volunteers.
- Map donation intake, food verification, matching, collection and closure.
- Define roles, minimum data fields and human approval points.
Deliverable: agreed workflow and sample schema.

## Phase 2 — Donation and recipient records
- Create donation and recipient templates.
- Validate required fields and timestamps.
- Store consented donation records in an authorised Sheet or database.
Deliverable: reliable record capture.

## Phase 3 — Matching assistant
- Extract food type, quantity, pickup location and available-until time.
- Filter recipients by location, stated capacity and availability.
- Show source records and last-updated time.
- Ask a human to confirm the match.
Deliverable: traceable candidate matching, not autonomous assignment.

## Phase 4 — Memory and knowledge
- Add approved platform FAQs and food-handling guidance documents.
- Use RAG with source references.
- Keep conversation threads separate.
- Escalate missing or conflicting guidance to an authorised human.
Deliverable: grounded FAQ assistant.

## Phase 5 — Workflow and human approval
- Route donation intake, recipient search, FAQ and other requests.
- Pause before assigning recipients or confirming collection.
- Resume only after an authorised human decision.
Deliverable: controlled workflow.

## Phase 6 — Notifications and reporting
- Add one approved channel such as Telegram.
- Add consent-aware donor/NGO notifications.
- Track pending, approved, collected, cancelled and completed statuses.
- Add retries and audit logs.
Deliverable: controlled coordination workflow.

## Phase 7 — Multi-agent expansion
Only after a single-agent workflow is stable, separate intake, matching, knowledge and operations roles. Define contracts, hand-off limits and failure handling.

## Release gates
Do not pilot with real food until human food-safety checks, recipient confirmation, consent, access controls, secure secrets, audit records and manual fallback are in place.
