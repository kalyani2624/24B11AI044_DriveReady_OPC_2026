"""SharePlate AI Day 6: LangGraph routing and specialist nodes."""

import csv
import os
import re
from pathlib import Path
from typing import Literal, TypedDict

from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END
from pydantic import BaseModel, Field

MODEL_ID = os.getenv("AUTOMATE_MODEL", "openai/gpt-oss-20b")
INVENTORY_FILE = Path("recipient directory_template.csv")

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise EnvironmentError("Set GROQ_API_KEY in your environment or Colab Secrets.")

llm = ChatGroq(model=MODEL_ID, temperature=0.1, max_retries=3)


class SharePlateState(TypedDict, total=False):
    """Shared information passed between graph nodes."""
    message: str
    intent: str
    reply: str
    sources: list[str]
    matches: list[dict]


class IntentResult(BaseModel):
    """Allowed intent routes for the SharePlate AI graph."""
    intent: Literal["recipient directory", "faq", "other"] = Field(
        description=(
            "recipient directory = asks about food donations for sale, recipient capacity, matching donations, "
            "or current dealer recipient directory. faq = SharePlate warranty, policy, "
            "inspection, document or business-process question. other = greeting "
            "or general food-donation question."
        )
    )


classifier = llm.with_structured_output(IntentResult)


def classify_node(state: SharePlateState) -> SharePlateState:
    """Use the LLM to classify the incoming message into one of three routes."""
    question = state.get("message", "").strip()
    if not question:
        return {"intent": "other", "reply": "Please enter a message."}

    prompt = (
        "Classify the message into exactly one of recipient directory, faq, other. "
        "Use recipient directory for live dealer recipient capacity searches; faq for SharePlate policies "
        "and procedures; other for greetings or general food-donation explanations. "
        "Return the structured intent only.\\n\\nMessage: " + question
    )
    try:
        result = classifier.invoke(prompt)
        return {"intent": result.intent}
    except Exception:
        return {
            "intent": "other",
            "reply": "I could not classify that request reliably. Please rephrase it.",
        }


def route_by_intent(state: SharePlateState) -> Literal["recipient directory", "faq", "other"]:
    """Select the next node using the classifier result."""
    intent = state.get("intent", "other")
    return intent if intent in {"recipient directory", "faq", "other"} else "other"


def recipient directory_node(state: SharePlateState) -> SharePlateState:
    """Search authorised local SharePlate recipient directory using Python filters."""
    question = state.get("message", "").lower()
    if not INVENTORY_FILE.exists():
        return {
            "matches": [],
            "sources": ["recipient directory_template.csv"],
            "reply": "The recipient directory file is missing. Ask staff to provide the current recipient directory.",
        }

    with INVENTORY_FILE.open("r", newline="", encoding="utf-8-sig") as file:
        rows = list(csv.DictReader(file))

    if not rows:
        return {
            "matches": [],
            "sources": ["recipient directory_template.csv"],
            "reply": "The recipient directory is empty. Ask SharePlate staff to add current donation records.",
        }

    budget = None
    match = re.search(r"(\d+(?:\.\d+)?)\s*lakh", question)
    if match:
        budget = int(float(match.group(1)) * 100000)
    else:
        match = re.search(r"(?:₹|rs\.?\s*)(\d{4,})", question)
        if match:
            budget = int(match.group(1))

    fuel = next((x for x in ["petrol", "diesel", "cng", "electric", "hybrid"] if x in question), "")
    transmission = next((x for x in ["automatic", "manual"] if x in question), "")
    body = next((x for x in ["suv", "hatchback", "sedan", "mpv"] if x in question), "")

    specific_terms = [
        word for word in re.findall(r"[a-z0-9]+", question)
        if len(word) > 3 and word not in {
            "find", "show", "available", "under", "below", "with", "from",
            "food donations", "food donation", "recipient capacity", "recipient directory", "price", "budget", "automatic",
            "manual", "petrol", "diesel", "electric", "donation", "donations",
            "hatchback", "sedan", "please", "have", "want"
        }
    ]

    results = []
    for row in rows:
        if str(row.get("status", "")).strip().upper() != "AVAILABLE":
            continue
        try:
            price = int(float(row.get("asking_price_inr", 0)))
        except (ValueError, TypeError):
            continue
        if budget is not None and price > budget:
            continue
        if fuel and fuel not in str(row.get("fuel_type", "")).lower():
            continue
        if transmission and transmission not in str(row.get("transmission", "")).lower():
            continue
        if body and body not in str(row.get("body_type", "")).lower():
            continue

        searchable = " ".join(
            str(row.get(k, "")) for k in
            ["make", "model", "variant", "year", "location", "body_type"]
        ).lower()
        if specific_terms and not any(term in searchable for term in specific_terms):
            continue
        results.append(row)

    if not results:
        return {
            "matches": [],
            "sources": ["recipient directory_template.csv"],
            "reply": "No matching donation marked AVAILABLE was found in the recipient directory file. Please confirm with SharePlate staff.",
        }

    lines = []
    for row in results[:5]:
        lines.append(
            f"{row.get('donation_id')} | {row.get('year')} {row.get('make')} "
            f"{row.get('model')} {row.get('variant')} | "
            f"₹{int(float(row.get('asking_price_inr', 0))):,} | "
            f"{row.get('fuel_type')} | {row.get('transmission')} | "
            f"{row.get('body_type')} | {row.get('location')} | "
            f"Verified: {row.get('last_verified_at')}"
        )

    evidence = "\\n".join(lines)
    prompt = (
        "You are SharePlate AI's recipient directory specialist. Answer only from these "
        "recipient directory rows. Never invent recipient capacity or details. Ask staff to reconfirm "
        "availability before a visit.\\n\\nDonor request: "
        + state.get("message", "") + "\\n\\nRecipients rows:\\n" + evidence
    )
    answer = llm.invoke(prompt).content
    return {
        "matches": results[:5],
        "sources": ["recipient directory_template.csv"],
        "reply": str(answer),
    }


DEALERSHIP_FAQ = [
    "Inspection: donors should arrange an independent mechanical inspection and review available service records.",
    "Warranty: coverage is donation- and dealer-specific; never promise it unless an approved written warranty document confirms it.",
    "Ownership transfer: requirements vary by jurisdiction; staff must check current official transport department requirements.",
    "Availability: recipient capacity must be checked against the current recipient directory. An old advertisement does not prove availability.",
]


def faq_node(state: SharePlateState) -> SharePlateState:
    """Answer SharePlate policy questions using approved reference facts."""
    prompt = (
        "You are SharePlate AI's SharePlate FAQ specialist. Answer only from these "
        "reference facts. If they do not answer the question, say the information "
        "is not in the available FAQ and ask the user to check with staff. Never "
        "invent policy or legal requirements. Respond only in English.\\n\\n"
        + "\\n".join(DEALERSHIP_FAQ)
        + "\\n\\nQuestion: " + state.get("message", "")
    )
    answer = llm.invoke(prompt).content
    return {"reply": str(answer), "sources": ["DEALERSHIP_FAQ in task.py"]}


def other_node(state: SharePlateState) -> SharePlateState:
    """Handle greetings and general food-donation questions."""
    prompt = (
        "You are SharePlate AI, an English-only food-donation assistant. Respond to "
        "greetings and general food-donation questions. Do not claim live recipient capacity, "
        "dealer CRM, or external service access. Do not invent current prices, "
        "availability, mileage, ratings, warranty, or legal requirements. "
        "Be concise and neutral.\\n\\nUser: " + state.get("message", "")
    )
    answer = llm.invoke(prompt).content
    return {"reply": str(answer), "sources": []}


builder = StateGraph(SharePlateState)
builder.add_node("classify", classify_node)
builder.add_node("recipient directory_agent", recipient directory_node)
builder.add_node("faq_agent", faq_node)
builder.add_node("general_agent", other_node)
builder.add_edge(START, "classify")
builder.add_conditional_edges(
    "classify",
    route_by_intent,
    {
        "recipient directory": "recipient directory_agent",
        "faq": "faq_agent",
        "other": "general_agent",
    },
)
builder.add_edge("recipient directory_agent", END)
builder.add_edge("faq_agent", END)
builder.add_edge("general_agent", END)
automate_graph = builder.compile()


def chat(message: str) -> dict:
    """Run a message through the graph and return its shared state."""
    if not message.strip():
        raise ValueError("Message cannot be empty.")
    result = automate_graph.invoke({"message": message.strip()})
    return {
        "intent": result.get("intent", "other"),
        "reply": result.get("reply", ""),
        "sources": result.get("sources", []),
        "matches": result.get("matches", []),
    }


def run_chat() -> None:
    """Run the interactive SharePlate AI graph."""
    print("SharePlate AI — LangGraph SharePlate Assistant")
    print("Routes: recipient directory, faq, other. Type exit to stop.")
    while True:
        message = input("\\nYou: ").strip()
        if message.lower() in {"exit", "quit", "bye"}:
            print("SharePlate AI: Goodbye.")
            break
        try:
            result = chat(message)
            print(f"\\n[Route: {result['intent']}]")
            print("\\nSharePlate AI:", result["reply"])
            if result["sources"]:
                print("Sources:", ", ".join(result["sources"]))
        except Exception as error:
            detail = str(error).lower()
            if "429" in detail or "rate limit" in detail:
                print("SharePlate AI: Rate limit reached. Wait and try again.")
            else:
                print(f"SharePlate AI: Request failed ({type(error).__name__}). Check your API key and model.")


if __name__ == "__main__":
    run_chat()
