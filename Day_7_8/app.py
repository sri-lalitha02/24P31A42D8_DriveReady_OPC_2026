
import uuid
import logging

from langgraph.types import Command
from team import team


# Logging setup
logging.basicConfig(
    filename="team.log",
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

print("Healthcare Support Agent is ready!")
print("Type 'quit' to exit.\n")


while True:
    msg = input("User (or 'quit'): ").strip()

    if msg.lower() == "quit":
        break

    if not msg:
        continue

    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        }
    }

    try:
        result = team.invoke(
            {"message": msg, "done": []},
            config,
            recursion_limit=10
        )

        if "__interrupt__" in result:
            review = result["__interrupt__"][0].value
            request = review["request"]

            print("\nHUMAN REVIEWER")
            print("Request:", request)

            answer = input("Approve? yes / no: ").strip()

            result = team.invoke(
                Command(resume=answer),
                config,
                recursion_limit=10
            )

        print("\nAssistant:", result.get("reply", "Request completed."))

        if result.get("sources"):
            print("Sources:", ", ".join(result["sources"]))

        print()

    except Exception as e:
        print("\nAssistant: Sorry, something went wrong.")
        print("Error:", e)
