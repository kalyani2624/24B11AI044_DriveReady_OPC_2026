"""Day 6: SharePlate intent routing with LangGraph."""
import os
from typing import Literal, TypedDict
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END

key = os.getenv("GROQ_API_KEY")
if not key:
    raise EnvironmentError("Set GROQ_API_KEY in the environment.")
llm = ChatGroq(model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"), temperature=0)

class SharePlateState(TypedDict, total=False):
    message: str
    intent: str
    reply: str

class Intent(BaseModel):
    intent: Literal["donation_intake", "recipient_search", "faq", "general"] = Field(
        description="Choose the best route for the user's SharePlate request."
    )

classifier = llm.with_structured_output(Intent)

def classify(state: SharePlateState) -> dict:
    """Classify a message into one of four SharePlate workflow routes."""
    result = classifier.invoke(
        "Classify this SharePlate message as donation_intake, recipient_search, faq, or general: "
        + state.get("message", "")
    )
    return {"intent": result.intent}

def route(state: SharePlateState) -> str:
    """Return a valid graph route, defaulting safely to general."""
    allowed = {"donation_intake", "recipient_search", "faq", "general"}
    return state.get("intent", "general") if state.get("intent") in allowed else "general"

def donation_node(state: SharePlateState) -> dict:
    """Explain the details required to register a donation."""
    return {"reply": "Please provide food type, quantity and unit, preparation time, pickup location, and available-until time. An authorised person must review the details."}

def recipient_node(state: SharePlateState) -> dict:
    """Explain recipient search limitations when no live directory is connected."""
    return {"reply": "Recipient search requires an authorised, current NGO/volunteer directory. No live directory is connected in this learning exercise, so I cannot claim a match or capacity."}

def faq_node(state: SharePlateState) -> dict:
    """Answer with a safe pointer to approved SharePlate reference material."""
    return {"reply": "Please consult the approved SharePlate guidance documents or ask an administrator. I will not invent policy or food-safety guidance."}

def general_node(state: SharePlateState) -> dict:
    """Handle greetings and general messages."""
    return {"reply": "Hello! I can help collect surplus-food donation details or explain how SharePlate works."}

builder = StateGraph(SharePlateState)
for name, fn in [
    ("classify", classify), ("donation_intake", donation_node),
    ("recipient_search", recipient_node), ("faq", faq_node), ("general", general_node)
]:
    builder.add_node(name, fn)
builder.add_edge(START, "classify")
builder.add_conditional_edges("classify", route, {
    "donation_intake": "donation_intake", "recipient_search": "recipient_search",
    "faq": "faq", "general": "general"
})
for name in ["donation_intake", "recipient_search", "faq", "general"]:
    builder.add_edge(name, END)
graph = builder.compile()

def run_message(message: str) -> dict:
    """Run one message through the SharePlate graph."""
    return graph.invoke({"message": message})

if __name__ == "__main__":
    while True:
        message = input("You (exit to stop): ").strip()
        if message.lower() in {"exit", "quit"}:
            break
        try:
            result = run_message(message)
            print(f"[{result.get('intent')}] {result.get('reply')}")
        except Exception as exc:
            print(f"Workflow error: {type(exc).__name__}: {exc}")
