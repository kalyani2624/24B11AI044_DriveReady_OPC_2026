# SharePlate — AI-Powered Food Redistribution Platform

**Tagline:** Don't Waste Food. Share Hope.

## Project overview
SharePlate is an AI-assisted food redistribution platform concept that connects surplus-food donors—restaurants, hotels, supermarkets, caterers and event organisers—with NGOs and volunteers who can collect and distribute suitable food to people in need.

The platform aims to reduce avoidable food waste by making donation information easier to register, find, verify and coordinate. The AI assistant helps users submit complete donation requests, searches approved information sources, answers questions from authorised guidance and prepares coordination updates. Important decisions remain under human control.

## Problem statement
Food businesses and event organisers may have surplus food at the end of a day or event, while nearby communities and support organisations may need food. Coordination is often handled through separate phone calls, messages and spreadsheets. It can be difficult to know what food is available, where it is located, how long it remains available and which organisation can collect it.

SharePlate proposes one coordinated workflow for capturing donation details, finding potential recipient organisations and tracking donation status, with human verification before a donation is confirmed.

## Objectives
- Reduce avoidable food waste through better donor-to-recipient coordination.
- Capture complete, structured donation information.
- Identify potential NGOs and volunteers using authorised location, food-category, capacity and availability records.
- Use an AI assistant to understand requests and ask for missing details.
- Maintain traceable donation records and status updates.
- Notify authorised people after review and approval.
- Keep food-safety and distribution decisions with responsible humans.

## Users and roles

| Role | Responsibilities |
|---|---|
| Donor | Registers surplus food and provides quantity, preparation time, pickup location and availability. |
| NGO / Volunteer | Reviews suitable donation opportunities and coordinates collection/distribution. |
| Admin / Coordinator | Verifies details, reviews recipient suitability, approves assignments and monitors status. |

## End-to-end workflow
1. **Donation intake:** A donor contacts SharePlate through the application or an enabled messaging channel.
2. **Information extraction:** The assistant identifies food type, quantity, unit, preparation time, pickup location and available-until time.
3. **Clarification:** If information is missing, the assistant asks follow-up questions.
4. **Validation:** Python and Pydantic validate required fields, types and allowed values.
5. **Recipient discovery:** The system searches authorised NGO/volunteer records using location, accepted food categories, capacity and availability.
6. **Human verification:** An authorised coordinator checks food condition, handling, time window, recipient suitability and collection feasibility.
7. **Approval:** The coordinator approves, declines or requests changes. An AI suggestion is never approval.
8. **Record and notify:** Approved donation details and status are stored; notifications are prepared or sent through configured integrations.
9. **Tracking:** Donation status is updated through collection and distribution, with an audit trail.

### Donation status lifecycle
DRAFT → SUBMITTED → UNDER_REVIEW → APPROVED → MATCHED → COLLECTION_CONFIRMED → COLLECTED → DISTRIBUTED

Alternative outcomes: NEEDS_INFORMATION, DECLINED, CANCELLED and EXPIRED. A status changes only after the event is confirmed by an authorised user or trusted integration.

## Main features
- Structured surplus-food donation registration.
- Missing-information detection and conversational clarification.
- Recipient/NGO discovery from authorised records.
- Location and availability-based candidate matching.
- Approved-document FAQ search using Retrieval-Augmented Generation (RAG).
- Conversation memory scoped to a donor or request.
- Human approval and workflow hand-off.
- Donation record management and status tracking.
- Telegram and Gmail notifications when configured.
- Google Sheets for a learning prototype; a database is preferable for production.

## AI agent architecture
SharePlate uses modular specialist agents rather than one unrestricted chatbot.

- **Donation Intake Agent:** Collects donation details and identifies missing fields.
- **Recipient Matching Agent:** Searches authorised recipient records and returns candidates; it does not invent capacity or confirm a match.
- **FAQ / Knowledge Agent:** Retrieves information from approved SharePlate documents using RAG.
- **Operations functions:** Prepare records and notification drafts; consequential actions require approval.
- **Supervisor Agent:** Selects the appropriate specialist and coordinates the workflow.
- **Human Approval Gate:** Pauses important actions until an authorised administrator approves or declines.

### High-level architecture

```text
 Donor / NGO / Volunteer / Admin
               |
               v
     Web Chat / Telegram
               |
               v
      Application Interface
               |
               v
     Supervisor / Orchestrator
               |
       +-------+--------+----------------+
       |                |                |
       v                v                v
 Donation Intake   Recipient Match   FAQ / RAG
 Agent              Agent             Agent
       |                |                |
       +----------------+----------------+
                        |
                        v
              Validation Services
           Python + Pydantic schemas
                        |
                        v
            Authorised Data Sources
          Google Sheets / Database
                        |
                        v
             Human Review & Approval
                        |
             +----------+----------+
             |                     |
             v                     v
       Donation Status        Notifications
        and Audit Log         Telegram / Gmail
```

## Technologies and purpose

| Technology | Purpose |
|---|---|
| Python | Application logic, validation, data processing and integrations. |
| LLM | Understands natural-language donation requests, classifies intent and drafts responses. |
| Groq API / langchain-groq | Access to the configured language model in learning exercises. |
| LangChain | Prompt templates, model calls, tools and agent construction. |
| LangGraph | Stateful workflows, routing, supervisor patterns, human hand-offs and checkpointing. |
| Pydantic | Validates structured donation data and allowed values. |
| Google Sheets / gspread | Simple prototype storage and operational tracking. |
| ChromaDB | Vector store for approved knowledge documents used by RAG. |
| Hugging Face sentence-transformers | Creates embeddings for semantic document retrieval. |
| Telegram Bot API | Optional donor/coordinator messaging channel. |
| Gmail API | Optional email notifications and administrator updates. |
| CSV | Lightweight sample data, test cases and local prototype records. |
| Google Colab | Learning and experimentation environment. |
| VS Code / GitHub | Local development and source control. |

A technology listed here is part of the intended design or learning stack; it is not proof that a live production integration is deployed.

## Data architecture

### Donation record
- donation_id: unique donation reference.
- donor_name: donor or organisation name.
- food_type: prepared meals, packed food, groceries or bakery items.
- quantity and unit: amount offered (meals, kg, packs or boxes).
- prepared_at: preparation/packing time supplied by donor.
- pickup_location: collection address or area.
- available_until: donor-stated availability deadline.
- status: current workflow state.
- approved_by and approved_at: human approval details.
- recipient_id: selected NGO/volunteer reference, once confirmed.
- created_at and updated_at: record timestamps.

### Recipient record
An authorised recipient directory should contain organisation/volunteer ID, name, service area, accepted food categories, stated capacity, availability window, contact route, verification status and last-updated timestamp. Access must be restricted and records kept current.

### Knowledge documents
RAG should use approved FAQs, operating procedures and trusted food-handling guidance. Retrieved answers should retain source information. If evidence is missing, the assistant must say it does not know and refer the question to an authorised person.

## Safety, privacy and reliability
- AI does **not** certify that food is safe to eat.
- An authorised human verifies food condition, preparation/handling, time limits and recipient suitability.
- Never invent NGOs, volunteer availability, capacity, collection confirmations or donation status.
- Search only authorised and current recipient records.
- Validate tool inputs before writing data or triggering integrations.
- Require human approval before confirming assignments or consequential record changes.
- Collect only required personal data and restrict access.
- Keep API keys and OAuth credentials in environment variables or a secret manager, never in Git.
- Log important state changes without recording secrets.
- Provide a safe fallback when a data source or integration is unavailable.

## Repository structure
```text
.
├── Day-01/                 # LLM basics and first assistant
├── Day-02/                 # Prompting, JSON and Python foundations
├── Day-03/                 # Basic agent and evaluation
├── Day-04/                 # Tools, Pydantic and Google Sheets
├── Day-05/                 # Conversation memory and RAG
├── Day-06/                 # LangGraph workflows and routing
├── Day-07/                 # Human approval workflow
├── Day-08/                 # Supervisor and specialist agents
├── Day-09/                 # Telegram, Sheets and Gmail helpers
├── docs/                   # Product, business, architecture and roadmap
└── requirements.txt
```

## Development stages
1. Build and test a reliable donation-intake assistant.
2. Add structured validation and controlled record storage.
3. Add approved-document RAG and conversation memory.
4. Build LangGraph routing and human approval.
5. Add specialist agents under a supervisor.
6. Connect Telegram, Google Sheets and Gmail with least-privilege credentials.
7. Add authenticated roles, persistent database, monitoring and audit logs.
8. Pilot with verified donors and recipient organisations before wider deployment.

## Current scope
This repository is a learning-stage prototype and architecture proposal. It demonstrates individual AI-agent concepts and SharePlate-oriented workflows. It is not yet a verified, production-ready food redistribution service. Live NGO/volunteer data, secure authentication, production database, deployment, messaging permissions and end-to-end operational testing are required before real-world use.

**SharePlate — Don't Waste Food. Share Hope.**
