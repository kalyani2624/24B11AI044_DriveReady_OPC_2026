# SharePlate — Business Model

## 1. Stakeholders
- Donors: restaurants, hotels, supermarkets, caterers and event organisers.
- Recipient partners: NGOs, community organisations and volunteers.
- Platform operators: SharePlate administrators and coordinators.

## 2. Value proposition
SharePlate aims to reduce the coordination effort involved in registering surplus food, finding suitable recipient organisations, confirming collection and tracking donation status. It provides structured information and a consistent approval process rather than replacing human judgement.

## 3. Possible operating models
- Free pilot with a small group of donors and NGOs.
- Sponsorship by local businesses or community organisations.
- CSR-supported deployment for a defined region.
- Grants or partnerships with food redistribution organisations.
- Optional software subscription for larger partner networks, if validated by demand.

No pricing or revenue is committed at this stage. The operating model should be selected after interviews with donors and recipient organisations.

## 4. Pilot approach
1. Interview potential donors and NGOs.
2. Map how surplus food is currently offered, accepted and collected.
3. Agree on minimum donation and recipient data fields.
4. Obtain permission to use sample or operational data.
5. Test one local workflow with human coordination.
6. Measure response time, record completeness, successful collections and failed matches.
7. Improve the workflow before expansion.

## 5. Cost considerations
Potential costs include LLM API usage, hosting, database/storage, messaging services, onboarding, support, monitoring and security. Use ordinary Python for validation, filtering and status updates; use LLM calls only where natural-language understanding or drafting is useful.

## 6. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Incorrect recipient availability | Use current authorised records and require recipient confirmation. |
| Unsafe food handling | Require qualified human assessment; AI never certifies food safety. |
| Missed collection window | Capture clear time fields and send approved reminders. |
| Privacy exposure | Minimise personal data and restrict access. |
| Duplicate or failed notifications | Use unique event IDs, retries and audit logs. |
| Low partner adoption | Co-design the process with donors and NGOs. |

## 7. Current status
SharePlate is a learning-stage project concept and prototype. A real service requires partner agreements, operational procedures, secure infrastructure and local legal/compliance review before launch.
