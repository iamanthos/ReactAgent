from tools.calculator import calculator
from tools.search import web_search


def executor_node(state):

    print("\n===== THOUGHT =====")
    print(state.get("thought"))

    print("\n===== ACTION =====")
    print(state.get("action"))

    print("\n===== ACTION INPUT =====")
    print(state.get("action_input", ""))

    action = state.get(
        "action",
        ""
    )

    # =====================
    # FINISH
    # =====================

    if action == "finish":

        return {
            "answer": state.get(
                "answer",
                "No answer generated"
            )
        }

    # =====================
    # CALCULATOR
    # =====================

    elif action == "calculator":

        result = calculator(
            state["action_input"]
        )

        print("\n===== OBSERVATION =====")
        print(result)

        return {
            "observation": result,
            "answer": result
        }

    # =====================
    # WEB SEARCH
    # =====================

    elif action == "web_search":

        result = web_search(
            state["action_input"]
        )

        print("\n===== OBSERVATION =====")
        print(result)

        return {
            "observation": str(result),
            "answer": str(result)
        }

    return {
        "answer": "No action executed"
    }