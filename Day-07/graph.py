"""LangGraph workflow with an explicit human approval checkpoint."""
from typing import TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import interrupt

from tools import parse_donation, save_donation


class SharePlateState(TypedDict, total=False):
    message: str
    donation: dict
    approved: bool
    reply: str


def register_donation(state: SharePlateState) -> dict:
    """Validate the donation details before requesting human review."""
    try:
        return {"donation": parse_donation(state["message"])}
    except (KeyError, ValueError) as error:
        return {"reply": f"Donation not submitted: {error}"}


def owner_review(state: SharePlateState) -> dict:
    """Pause the graph until an authorised person approves or declines."""
    decision = interrupt({
        "question": "Review the donation details. Approve this record?",
        "donation": state["donation"],
    })
    return {"approved": str(decision).strip().lower() in {"yes", "y", "true"}}


def record_donation(state: SharePlateState) -> dict:
    """Save the donation only after approval."""
    save_donation(state["donation"])
    return {"reply": "Donation record saved after approval. Food safety and recipient suitability still require human verification."}


def decline_donation(state: SharePlateState) -> dict:
    return {"reply": "Donation record was not saved because approval was declined."}


builder = StateGraph(SharePlateState)
builder.add_node("register", register_donation)
builder.add_node("owner_review", owner_review)
builder.add_node("save", record_donation)
builder.add_node("decline", decline_donation)
builder.add_edge(START, "register")
builder.add_conditional_edges(
    "register",
    lambda state: "owner_review" if state.get("donation") else END,
    {"owner_review": "owner_review", END: END},
)
builder.add_conditional_edges(
    "owner_review",
    lambda state: "save" if state.get("approved") else "decline",
    {"save": "save", "decline": "decline"},
)
builder.add_edge("save", END)
builder.add_edge("decline", END)
graph = builder.compile(checkpointer=InMemorySaver())
