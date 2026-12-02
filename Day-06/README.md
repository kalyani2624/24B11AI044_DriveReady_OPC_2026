# Day 6 — Workflows with LangGraph

## Objective

Create a SharePlate workflow that routes different requests to the appropriate processing path.

## Workflow design

- Donation registration: collect and validate donation details.
- Recipient search: search authorised recipient records.
- FAQ: retrieve information from approved documents.
- General: handle greetings and requests outside the other paths.

## Concepts

- Fixed workflows versus autonomous agents.
- Planning patterns: ReAct and Plan-and-Execute.
- Shared graph state using `TypedDict`.
- Nodes and edges.
- Conditional routing.
- Graph compilation, invocation and streaming.
- Visualising the graph.

## Test

Send at least one message through each route. Check the selected intent, node output and final response. Compare the generated graph with the intended workflow.

## Safety

Recipient search should return candidate organisations only. An authorised person must verify capacity and suitability before an assignment is confirmed.
