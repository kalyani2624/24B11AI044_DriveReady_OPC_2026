# Day 8 — Supervisor and Specialist Agents

## Objective

Organise the SharePlate assistant into a supervisor and specialist agents with clearly defined responsibilities.

## Specialist responsibilities

- **Donation Intake:** collects and checks the required donation details.
- **Recipient Matching:** searches authorised NGO and volunteer records and returns potential matches.
- **Donation Operations:** updates approved donation records and prepares coordination details.
- **Supervisor:** selects the next specialist based on the request and current workflow state.

## Workflow

A request reaches the supervisor, which routes it to the relevant specialist. When a proposed recipient assignment is ready, the workflow pauses for authorised human approval. Approved actions can proceed to operations; rejected actions are not confirmed.

## Concepts

- Multi-agent architecture.
- Supervisor routing.
- Shared state and hand-offs.
- Structured decisions.
- Human approval.
- Logging and error handling.

## Verification

Test an FAQ, an incomplete donation request, a recipient search, an approved assignment and a rejected assignment. Review the logs and confirm that only approved actions update the donation record.

Single agent: One agent tries to handle every task.

Multi-agent: Different agents handle different tasks, and a supervisor coordinates them.