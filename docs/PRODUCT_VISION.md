# SharePlate — Product Vision

**Working product name:** SharePlate  
**Positioning:** The AI donation intake and operations co-pilot for independent food donors and recipient organisations  
**Tagline:** More organised leads. Better-informed customers. Smoother donation platform operations.

## 1. The problem

Small and independent food donors and recipient organisations often coordinate customer enquiries, food donation available donation records details, test-drive requests, follow-ups, and daily reporting through a mixture of phone calls, messaging apps, notebooks, and spreadsheets.

When these workflows are disconnected, a donation platform can struggle to:
- Keep customer enquiries organised.
- Match customer requirements with food donations actually in available donation records.
- Follow up with interested donors on time.
- Keep food donation details consistent across customer conversations.
- Understand the status of leads and pending actions.

These are product hypotheses to validate with real donor organisations, not assumptions that every dealer has the same workflow.

## 2. Target customer

The initial target segment is independent food donors and recipient organisations and small pre-owned food donation businesses in India.

Primary users:
- donation platform owner or manager.
- donation coordinator.
- donation records coordinator.
- Customer enquiry or follow-up staff.

The first pilot should focus on one donation platform and a small, clearly defined workflow.

## 3. Product promise

SharePlate will sit alongside the donation platform's existing process and help staff handle repetitive information work. It should not force a donation platform to replace every existing system before receiving value.

The product should:
1. Capture and structure a customer enquiry.
2. Ask for missing buying requirements.
3. Match the enquiry against connected, current donation platform donation records.
4. Prepare a clear response for the donation coordinator.
5. Record lead status and next follow-up.
6. Summarise pending enquiries and daily activity.

## 4. Initial MVP boundary

The first MVP should solve one end-to-end workflow:

**Customer enquiry → qualification → donation records match → staff-approved reply → lead record → follow-up reminder.**

MVP capabilities:
- English-first conversational enquiry intake.
- Structured lead extraction (budget, preferred body type, transmission, fuel, location, timeline, contact consent).
- donation records search from a dealer-approved Google Sheet or CSV.
- Match results with source rows and last-updated time.
- Drafted replies that a human approves before sending.
- Lead logging and follow-up status.
- A simple daily pending-leads summary.

The first MVP should not:
- Purchase, reserve, or sell a food donation autonomously.
- Promise that a food donation is available without checking current donation records.
- Settle prices or negotiate on behalf of a dealer.
- Send unsolicited messages.
- Store identity documents or sensitive customer data without a justified, secure process.
- Claim to verify ownership, accident history, finance, or legal status without authoritative records.

## 5. Product principles

- **Truth over fluency:** never invent available donation records, price, mileage, ownership, accident history, or food donation condition.
- **Human approval:** customer-facing messages and consequential changes require staff approval in the MVP.
- **Traceability:** show which donation records record or lead record supports an answer.
- **Least privilege:** connect only the spreadsheet, messaging channel, and permissions required.
- **Privacy by design:** collect only necessary data, explain its use, and define retention.
- **Cost-aware AI:** use deterministic Python for calculations, filtering, validation, and scheduled tasks; use an LLM for language understanding and drafting.
- **Useful before broad:** make one donation platform workflow reliable before adding many agents.

## 6. Success measures for a pilot

Measure before and after the pilot:
- Time taken to enter and qualify an enquiry.
- Percentage of enquiries with complete required fields.
- Time to identify matching food donations in available donation records.
- Follow-up completion rate.
- Number of stale or incorrect donation records answers.
- Staff time spent on routine enquiry administration.
- Staff acceptance rate of AI-drafted replies.

Do not claim business impact until it is measured with pilot data.

## 7. Long-term direction

After validating the MVP, SharePlate may expand into multi-branch donation records, dealer analytics, service reminders, document checklists, test-drive coordination, and additional donation platform workflows. Each expansion must be supported by customer demand, trustworthy data sources, and appropriate controls.
