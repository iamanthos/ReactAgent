import json

from config import llm
from prompts.react_prompt import REACT_PROMPT


def reasoner_node(state):

    prompt = REACT_PROMPT.format(
        query=state["query"],
        observation=state.get(
            "observation",
            ""
        )
    )

    response = llm.invoke(
        prompt
    )

    print("\n===== REASONER RAW =====")
    print(repr(response.content))

    try:

        data = json.loads(
            response.content
        )

        return {
            "thought": data.get(
                "thought",
                ""
            ),
            "action": data.get(
                "action",
                ""
            ),
            "action_input": data.get(
                "action_input",
                ""
            ),
            "answer": data.get(
                "answer",
                ""
            ),
            "iteration": state.get(
                "iteration",
                0
            ) + 1
        }

    except Exception as e:

        print("\n===== PARSE ERROR =====")
        print(e)

        return {
            "thought": "Parse failure",
            "action": "finish",
            "answer": "Unable to process response"
        }