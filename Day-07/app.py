"""Run the SharePlate human-approval donation workflow."""
from uuid import uuid4

from langgraph.types import Command

from graph import graph


def main() -> None:
    print("SharePlate — Donation registration")
    print("Format: donor name, food type, quantity, location, available-until")
    print("Food types: prepared meals, packed food, groceries, bakery items")
    while True:
        message = input("\nDonation (or quit): ").strip()
        if message.lower() in {"quit", "exit"}:
            break
        config = {"configurable": {"thread_id": str(uuid4())}}
        try:
            result = graph.invoke({"message": message}, config)
            if "__interrupt__" in result:
                review = result["__interrupt__"][0].value
                print("Approval required:", review)
                decision = input("Authorised admin approval (yes/no): ").strip().lower()
                result = graph.invoke(Command(resume=decision), config)
            print(result.get("reply", "Workflow finished."))
        except Exception as error:
            print(f"Could not process this donation: {type(error).__name__}: {error}")


if __name__ == "__main__":
    main()
