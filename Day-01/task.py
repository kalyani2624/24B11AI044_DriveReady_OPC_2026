from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser

load_dotenv("Day-01/.env")

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

system_prompt = """
You are SharePlate, an assistant for surplus-food donation coordination.

Collect the following details:
1. Food type
2. Quantity and unit
3. Preparation time
4. Pickup location
5. Available-until time

Ask for missing information instead of guessing.

Never invent NGOs, volunteer availability,
recipient capacity or collection status.

Never certify food as safe.
An authorised person must inspect food
and approve important actions.

This prototype has no live recipient directory,
database or messaging integration.

Do not claim that a request was forwarded
to an NGO or that pickup was arranged.

Reply in clear, simple English.
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])

chain = prompt | llm | StrOutputParser()

MAX_TURNS = 8
chat_history = []

def ask_shareplate(question):
    answer = chain.invoke({
        "history": chat_history,
        "question": question
    })

    chat_history.extend([
        HumanMessage(content=question),
        AIMessage(content=answer)
    ])

    del chat_history[:-MAX_TURNS * 2]

    return answer

def reset_memory():
    chat_history.clear()
    print("Memory cleared!")

print("SharePlate Memory Test")

print("You: We have 20 meals for donation.")
print("SharePlate:", ask_shareplate("We have 20 meals for donation."))

print("\nYou: They are vegetarian.")
print("SharePlate:", ask_shareplate("They are vegetarian."))

reset_memory()

print("You: What details did I provide earlier?")
print("SharePlate:", ask_shareplate(
    "What details did I provide earlier?"
))