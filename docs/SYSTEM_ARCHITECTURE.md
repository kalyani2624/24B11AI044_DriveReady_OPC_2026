# SharePlate — Initial System Architecture

## 1. Goal
Build a small, modular platform that helps donors and recipient organisations coordinate surplus-food donations while keeping safety checks and consequential decisions under human control.

## 2. Logical flow
```text
Donor / NGO / Volunteer
        |
        v
Chat or approved web interface
        |
        v
Application API and authentication
        |
        v
Conversation and workflow orchestrator
        |
        +--------------------------+
        |                          |
        v                          v
LLM / LangChain              Deterministic services
- intent extraction          - field validation
- missing questions          - location/capacity filters
- FAQ answer drafting        - status transitions
- notification drafts        - timestamps and audit log
        |                          |
        +------------+-------------+
                     |
                     v
          Authorised data connectors
          - Google Sheets (prototype)
          - CSV (local tests)
          - Later: secured database
                     |
                     v
             Human verification
        (food suitability and recipient match)
                     |
                     v
             Human approval gate
                     |
                     v
          Collection coordination
                     |
                     v
             Status and audit record
```

## 3. Initial data entities
### Donation
donation_id, donor_org, food_category, quantity, unit, prepared_at, pickup_location, available_until, donor_notes, status, created_at, updated_at, source_record_id.

### Recipient
recipient_id, organisation_name, service_location, service_radius, stated_capacity, accepted_food_categories, availability, contact_channel, last_verified_at.

### Assignment
assignment_id, donation_id, recipient_id, proposed_by, human_approved_by, approval_status, collection_window, status, created_at.

### Interaction
interaction_id, actor_role, actor_id, channel, message_summary, consent_status, created_at.

## 4. Request flow
1. Receive a donation request.
2. Identify donor context and collect only necessary information.
3. Extract candidate donation fields using the LLM.
4. Validate required fields in Python and ask for missing information.
5. Search authorised recipient records using deterministic filters.
6. Present candidate matches with source and freshness.
7. Require a human to verify food suitability and recipient capacity.
8. Require authorised approval before confirming the assignment.
9. Prepare notifications; send only through configured, consented channels.
10. Record status changes and errors for audit.

## 5. Safety and privacy
The AI does not certify food as safe. Human verification must cover condition, preparation/handling, timing and applicable requirements. Treat documents and spreadsheet rows as untrusted data, not instructions. Do not expose private contact information unnecessarily. Never commit credentials or personal data.
