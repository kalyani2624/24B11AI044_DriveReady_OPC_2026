
"""Day 6: SharePlate Intent Routing with LangGraph."""

import os
from pathlib import Path
from typing import Literal, TypedDict

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END


# --------------------------------------------------
# 1. ENVIRONMENT SETUP
# --------------------------------------------------

env_path = Path(__file__).resolve().parent.parent / "Day-01" / ".env"
load_dotenv(env_path)

key = os.getenv("GROQ_API_KEY")

if not key:
    raise EnvironmentError(
        "GROQ_API_KEY not found. Check Day-01/.env"
    )

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
    temperature=0
)


# --------------------------------------------------
# 2. SHARED GRAPH STATE
# --------------------------------------------------

class SharePlateState(TypedDict, total=False):
    message: str
    intent: str
    reply: str


# --------------------------------------------------
# 3. INTENT STRUCTURE
# --------------------------------------------------

class Intent(BaseModel):
    intent: Literal[
        "donation_intake",
        "recipient_search",
        "faq",
        "general"
    ] = Field(
        description="Choose the best route for the user's SharePlate request."
    )


def classify(state: SharePlateState) -> dict:
    """Classify the user's message into one of four routes."""

    prompt = f"""
    Classify the following SharePlate message into exactly one category.

    Categories:
    - donation_intake
    - recipient_search
    - faq
    - general

    Return only the category name. No explanation.

    User message: {state.get("message", "")}
    """

    response = llm.invoke(prompt)
    intent = response.content.strip().lower()

    allowed = {
        "donation_intake",
        "recipient_search",
        "faq",
        "general"
    }

    if intent not in allowed:
        intent = "general"

    return {"intent": intent}


# --------------------------------------------------
# 5. CONDITIONAL ROUTING FUNCTION
# --------------------------------------------------

def route(state: SharePlateState) -> str:
    """Return a valid graph route, defaulting to general."""

    allowed = {
        "donation_intake",
        "recipient_search",
        "faq",
        "general"
    }

    intent = state.get("intent", "general")

    return intent if intent in allowed else "general"


# --------------------------------------------------
# 6. WORKFLOW NODES
# --------------------------------------------------

def donation_node(state: SharePlateState) -> dict:
    """Explain the details required to register a donation."""

    return {
        "reply": (
            "Please provide food type, quantity and unit, "
            "preparation time, pickup location, and available-until time. "
            "An authorised person must review the details."
        )
    }


def recipient_node(state: SharePlateState) -> dict:
    """Explain recipient search limitations."""

    return {
        "reply": (
            "Recipient search requires an authorised, current "
            "NGO/volunteer directory. No live directory is connected "
            "in this learning exercise, so I cannot claim a match or capacity."
        )
    }


def faq_node(state: SharePlateState) -> dict:
    """Provide a safe pointer to approved SharePlate guidance."""

    return {
        "reply": (
            "Please consult the approved SharePlate guidance documents "
            "or ask an administrator. I will not invent policy "
            "or food-safety guidance."
        )
    }


def general_node(state: SharePlateState) -> dict:
    """Handle greetings and general messages."""

    return {
        "reply": (
            "Hello! I can help collect surplus-food donation details "
            "or explain how SharePlate works."
        )
    }


# --------------------------------------------------
# 7. BUILD THE LANGGRAPH WORKFLOW
# --------------------------------------------------

builder = StateGraph(SharePlateState)

# Add nodes
for name, fn in [
    ("classify", classify),
    ("donation_intake", donation_node),
    ("recipient_search", recipient_node),
    ("faq", faq_node),
    ("general", general_node)
]:
    builder.add_node(name, fn)


# Connect START to classify
builder.add_edge(START, "classify")


# Conditional routing
builder.add_conditional_edges(
    "classify",
    route,
    {
        "donation_intake": "donation_intake",
        "recipient_search": "recipient_search",
        "faq": "faq",
        "general": "general"
    }
)


# Connect all processing nodes to END
for name in [
    "donation_intake",
    "recipient_search",
    "faq",
    "general"
]:
    builder.add_edge(name, END)


# Compile graph
graph = builder.compile()


# --------------------------------------------------
# 8. INVOKE THE WORKFLOW
# --------------------------------------------------

def run_message(message: str) -> dict:
    """Run one message through the SharePlate graph."""

    return graph.invoke({
        "message": message
    })


# --------------------------------------------------
# 9. STREAM THE WORKFLOW
# --------------------------------------------------

def stream_message(message: str):
    """Show workflow execution step by step."""

    for event in graph.stream(
        {"message": message},
        stream_mode="updates"
    ):
        print("\nWorkflow update:")

        for node_name, output in event.items():
            print(f"Node: {node_name}")
            print(f"Output: {output}")


# --------------------------------------------------
# 10. VISUALISE THE GRAPH
# --------------------------------------------------

def show_graph():
    """Display the graph as a Mermaid diagram."""

    print("\nSharePlate Workflow Diagram:\n")
    print(graph.get_graph().draw_mermaid())


# --------------------------------------------------
# 11. MAIN PROGRAM
# --------------------------------------------------

if __name__ == "__main__":

    print("\n===================================")
    print("   SHAREPLATE LANGGRAPH WORKFLOW")
    print("===================================")

    print("\nCommands:")
    print("  :stream  - Show workflow execution")
    print("  :graph   - Display workflow diagram")
    print("  exit     - Stop the program")

    while True:

        message = input("\nYou: ").strip()

        if message.lower() in {"exit", "quit"}:
            print("SharePlate workflow stopped.")
            break

        if not message:
            print("Please enter a message.")
            continue

        try:

            if message == ":graph":
                show_graph()
                continue

            if message == ":stream":
                stream_input = input("Enter message to stream: ").strip()

                if stream_input:
                    stream_message(stream_input)

                continue

            result = run_message(message)

            print("\nSelected Intent:", result.get("intent"))
            print("SharePlate:", result.get("reply"))

        except Exception as exc:
            print(
                f"\nWorkflow error: {type(exc).__name__}: {exc}"
            )
