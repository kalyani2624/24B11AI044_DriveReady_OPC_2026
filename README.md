# SharePlate

**AI-Powered Food Redistribution Platform**  
*Don't Waste Food. Share Hope.*

SharePlate is a platform concept that helps food donors connect with NGOs and volunteers to coordinate surplus-food donations.

## Problem

Restaurants, hotels, supermarkets, caterers and event organisers may have surplus food while nearby communities need food. Donation coordination can be difficult when details are spread across calls, messages and spreadsheets.

## Objective

Build an assistant that helps capture donation details, identify potential recipient organisations, coordinate collection and maintain clear donation records.

## Core workflow

**Donation request → detail collection → recipient search → human verification and approval → collection coordination → status update.**

## Main features

- Register surplus-food donations with food type, quantity, preparation time, pickup location and availability.
- Ask for missing details before processing a request.
- Search authorised NGO and volunteer records by location, stated capacity and availability.
- Answer platform questions using approved reference documents.
- Prepare notifications for review and maintain donation status records.
- Keep important decisions under authorised human control.

## Roles

- **Donor:** submits surplus-food details and collection availability.
- **NGO / Volunteer:** reviews suitable donation opportunities and coordinates collection.
- **Admin:** verifies details, approves assignments and monitors donation status.

## Safety and privacy

The AI assistant does not certify food as safe. An authorised person must verify food condition, handling, timing and recipient suitability before confirming a donation. Do not invent recipient capacity, collection availability or safety guidance. Use only authorised records and collect the minimum personal information needed.

## Learning implementation

The daily folders contain practical exercises using Python, LangChain, LangGraph, structured output, memory, RAG, tools and integrations. Each exercise applies the day's concept to the SharePlate food-donation workflow.

| Day | Focus |
|---|---|
| Day 1 | LLM basics and conversational assistant |
| Day 2 | Prompt engineering, JSON and Python foundations |
| Day 3 | First basic AI agent and testing |
| Day 4 | Tools, Pydantic validation and Google Sheets |
| Day 5 | Conversation memory and RAG |
| Day 6 | Routing and workflows with LangGraph |
| Day 7 | Human hand-off and approval |
| Day 8 | Supervisor and specialist agents |
| Day 9 | Telegram, Google Sheets and Gmail integration |

## Repository structure

- `Day-01` to `Day-09`: daily learning exercises, source files and tests.
- `docs/`: product vision, business model, system architecture and roadmap.
- `requirements.txt`: shared Python dependencies.

## Current scope

This is a learning prototype. External donor, NGO, Telegram, Gmail and Google Sheets integrations must be configured and tested before use. Use sample data during development. Do not use the prototype to make autonomous food-safety or distribution decisions.

## Security

Keep API keys, access tokens, service-account files and private contact information out of GitHub. Store credentials in environment variables or an approved secret manager.
