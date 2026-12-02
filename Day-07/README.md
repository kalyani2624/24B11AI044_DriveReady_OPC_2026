# Day 7 — Human Hand-off and Approval

## Objective

Add a human approval point to the SharePlate workflow so important actions are not completed automatically.

## Workflow

1. Receive a donation request.
2. Collect and validate the required details.
3. Identify potential recipient organisations.
4. Pause the workflow for authorised human review.
5. Continue only after an approval decision.
6. Record the decision and updated status.

## Concepts

- Human-in-the-loop workflows.
- Interrupt and resume.
- Checkpointing and thread IDs.
- Approval and rejection paths.
- Local development with Python and VS Code.

## Test

Try an approved request, a rejected request and an incomplete request. Confirm that rejected or incomplete requests do not create a confirmed assignment.

## Safety

Approval must come from an authorised person. Food condition and recipient suitability must be checked by a responsible human; the AI must not certify food as safe.
