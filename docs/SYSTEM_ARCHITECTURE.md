# SharePlate — System Architecture

## 1. Architecture overview

SharePlate is designed as a modular, human-supervised food redistribution platform. The AI layer understands messages and coordinates specialist tasks. Deterministic Python services validate data and apply exact filters. Authorised data sources provide donation and recipient information. Human coordinators verify safety and approve consequential actions.

## 2. Logical architecture

```text
Donor / NGO / Volunteer / Admin
              |
              v
      User Interface / Telegram
              |
              v
      Application API Layer
              |
              v
       Supervisor (LangGraph)
              |
      +-------+---------+----------------+
      |                 |                |
      v                 v                v
 Donation Intake   Recipient Search   FAQ / RAG
      Agent             Agent           Agent
      |                 |                |
      +-----------------+----------------+
                        |
                        v
              Python Validation Layer
                  Pydantic Models
                        |
                        v
              Authorised Data Services
             Google Sheets / Database
                        |
                        v
              Human Approval Checkpoint
                        |
               +--------+--------+
               |                 |
               v                 v
          Status / Audit     Notifications
          and Tracking       Telegram / Gmail
```

## 3. Main components

### User interface and channels
A web interface is the intended primary interface. Telegram can be enabled as an additional intake and notification channel after bot credentials, user permissions and consent rules are configured.

### Application/API layer
Receives messages, identifies the user role, creates a request/session ID and passes the message to the workflow. Authentication and role-based access are required before production use.

### Supervisor and agents
LangGraph manages workflow state and conditional routing.
- Donation Intake Agent: extracts required donation details and asks follow-up questions.
- Recipient Search Agent: queries approved NGO/volunteer records and returns possible candidates.
- FAQ/RAG Agent: retrieves relevant sections from approved reference documents.
- Operations functions: save approved records and prepare notifications.
- Supervisor: selects a specialist and controls hand-offs.

### Validation layer
Python performs deterministic validation, normalisation, matching filters and status transitions. Pydantic schemas validate data types, required fields, allowed food categories and positive quantities. The LLM must not be the final validator.

### Data layer
Prototype: Google Sheets and CSV files for controlled sample records.
Future deployment: a database with authenticated access, backups, indexes and audit history.

### Knowledge layer
Approved FAQ and operating documents are split into chunks, embedded using a sentence-transformer model and stored in ChromaDB. At question time, RAG retrieves relevant chunks and supplies them to the language model. The answer should retain source/page references and abstain when evidence is missing.

### Integration layer
- Google Sheets: prototype donation and recipient records.
- Telegram: optional message intake and status notifications.
- Gmail: optional coordinator email notifications.
Each integration requires credentials, least-privilege access, retry handling, duplicate prevention and audit logging.

## 4. Core data entities

### Donation
- donation_id
- donor_id / donor_name
- food_type
- quantity and unit
- prepared_at
- pickup_location
- available_until
- storage/handling notes supplied by donor
- status
- approved_by and approved_at
- recipient_id
- created_at and updated_at

### Recipient organisation
- recipient_id
- organisation_name
- service_location / coverage area
- accepted_food_categories
- stated_capacity
- availability_window
- contact_channel
- verification_status
- last_verified_at

### User
- user_id
- role (donor, recipient/volunteer, admin)
- display_name
- contact details required for coordination
- consent and access status

### Interaction / audit event
- event_id
- request_id
- actor_id
- event_type
- previous_status and new_status
- timestamp
- source/integration result

Collect only information needed for the workflow. Avoid storing identity documents, payment credentials or unrelated personal information.

## 5. Donation processing sequence

1. Donor submits a request.
2. Intake agent extracts candidate fields.
3. Assistant asks for missing required details.
4. Pydantic validates the structured donation record.
5. Recipient search filters current authorised records.
6. Coordinator checks food condition, time window, capacity and collection suitability.
7. LangGraph pauses for explicit human approval.
8. On approval, operations writes the record and prepares notifications.
9. Recipient confirms collection; status is updated from a trusted response.
10. Collection/distribution completion is recorded by an authorised person.

If any source is unavailable or stale, the workflow should stop or request manual verification rather than guessing.

## 6. State and status design

Suggested donation states:
- DRAFT
- SUBMITTED
- NEEDS_INFORMATION
- UNDER_REVIEW
- APPROVED
- MATCHED
- COLLECTION_CONFIRMED
- COLLECTED
- DISTRIBUTED
- DECLINED
- CANCELLED
- EXPIRED

State transitions must be validated in Python and authorised by role. AI text alone must not change a donation to APPROVED, COLLECTED or DISTRIBUTED.

## 7. Safety and reliability controls

- Human verification of food condition and handling; AI never certifies food safety.
- Recipient matches are candidates until the organisation confirms capacity and collection.
- Human approval before assignment confirmation or external communication.
- Input validation and output checks on every tool.
- Role-based access and least-privilege integration credentials.
- Request IDs and idempotency keys to prevent duplicate records/messages.
- Retry limits, timeouts and clear error states.
- Audit logs for status changes and approvals.
- RAG source references and refusal when relevant evidence is missing.
- Manual fallback when a connected service fails.

## 8. Deployment evolution

**Learning prototype:** Google Colab, Python, LangChain/LangGraph, sample CSV/Sheets data and test bot accounts.

**Supervised pilot:** authenticated web application, persistent database, approved partner directory, admin review dashboard, Telegram/Gmail integration, monitoring and backups.

**Production:** deployment architecture chosen after pilot validation, with security review, privacy controls, operational support, disaster recovery and partner agreements.
