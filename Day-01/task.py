"""Day 1: First SharePlate LLM call and short conversation memory."""
import os
from google.colab import userdata
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage, AIMessage

key = userdata.get("GROQ_API_KEY")
if not key:
    raise ValueError("Add GROQ_API_KEY to Colab Secrets.")
os.environ["GROQ_API_KEY"] = key

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0)
system = """You are SharePlate, an assistant for surplus-food donation coordination.
Ask for food type, quantity, preparation time, pickup location and available-until time.
Do not invent NGOs, recipient capacity, collection status or food-safety claims.
An authorised person must verify food condition and approve important actions.
This learning exercise has no live database or messaging integration.
Reply clearly and briefly."""
prompt = ChatPromptTemplate.from_messages([
    ("system", system), MessagesPlaceholder("history"), ("human", "{question}")
])
chain = prompt | llm | StrOutputParser()
history = []

def ask_shareplate(question: str) -> str:
    """Ask the assistant and retain the latest eight user/assistant turns."""
    if not question.strip():
        raise ValueError("Enter a question.")
    answer = chain.invoke({"history": history, "question": question.strip()})
    history.extend([HumanMessage(content=question.strip()), AIMessage(content=answer)])
    del history[:-16]
    return answer

def reset_memory() -> None:
    """Clear this notebook session's conversation history."""
    history.clear()

if __name__ == "__main__":
    print("SharePlate Day 1 — type exit to stop, reset to clear memory.")
    while True:
        q = input("You: ").strip()
        if q.lower() in {"exit", "quit"}:
            break
        if q.lower() == "reset":
            reset_memory()
            print("Memory cleared.")
            continue
        try:
            print("SharePlate:", ask_shareplate(q))
        except Exception as exc:
            print(f"Request failed: {type(exc).__name__}: {exc}")
