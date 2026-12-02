# SharePlate 🍲
**AI-Powered Food Redistribution Platform**  
*Don't Waste Food. Share Hope.*

SharePlate connects restaurants, hotels, supermarkets, event organisers and caterers with NGOs and volunteers who can collect and distribute surplus food to people in need.

This repository is also the Drive Ready OPC 2026 daily learning submission. Each day contains the trainer's learning task adapted to the SharePlate use case. The original learning sequence and concepts are retained.

## The problem
Surplus food is often wasted while nearby communities need food. Donors and NGOs may coordinate through calls, messages and spreadsheets, making it difficult to share accurate food details, find a suitable recipient quickly and coordinate collection.

## Initial MVP
**Donation request → detail collection → recipient matching → human approval → collection coordination → status record.**

- Capture food type, quantity, preparation time, pickup location and available-until time.
- Ask for missing information before processing a donation.
- Find potential NGOs/volunteers using location, capacity and availability records.
- Answer platform FAQs from approved documents using RAG.
- Draft notifications and keep donation status records.
- Require an authorised human to verify food suitability and approve consequential actions.

## What SharePlate does not do
The learning prototypes do not certify food as safe, guarantee an NGO can collect it, or independently confirm donor claims. They do not replace food-safety checks or human judgement. Do not invent donor records, recipient capacity, collection availability or safety rules. No live NGO network or messaging integration is assumed unless explicitly configured.

## Daily learning
- Day 1: LLM chatbot foundation — donation assistant prompt and conversation memory.
- Day 2: Prompt engineering and Python foundations — donation intents, structured JSON and memory.
- Day 3: First basic agent — donation support agent and test cases.
- Day 4: Tools and Google Sheets — search recipients, validate donation details and log consented requests.
- Day 5: Memory and RAG — thread memory and approved food-donation guidance.
- Day 6: LangGraph workflows — route donation, recipient search, FAQ and general requests.
- Day 7: Human hand-off and approval — pause before important donation actions.
- Day 8: Supervisor and specialist agents — donation intake, NGO matching and operations.
- Day 9: Telegram, Google Sheets and Gmail — controlled notifications and tracking, where configured.
- Days 10–12: Add the trainer's remaining materials when those folders are supplied; do not invent their tasks.

## Product principles
1. Truth over fluency: never invent food details, recipient capacity or collection status.
2. Human food-safety checks: AI does not certify food as safe.
3. Human approval: require approval before confirming assignments or consequential updates.
4. Traceability: keep source records and timestamps.
5. Privacy: collect only necessary donor/recipient information.
6. Least privilege: use only authorised sheets, channels and accounts.
7. Cost-aware AI: use Python for validation, matching and calculations; use LLMs for language tasks.

## Current status
Learning prototype and product discovery. Live donor/NGO integrations are not assumed. Use synthetic/sample records for tests and obtain permission before using real personal or organisation data.

## Security
Never commit API keys, .env files, access tokens, private service-account JSON, or personal data.
