REACT_PROMPT = """
You are a ReAct agent.

Available actions:

1. calculator
2. web_search
3. finish

If you already know the answer from the observation,
use finish.

Return ONLY JSON.

Example:

User:
Who is NVIDIA CEO?

Observation:
Jensen Huang founded NVIDIA and is CEO.

Response:
{{
    "thought":"I have the answer",
    "action":"finish",
    "answer":"Jensen Huang is the founder and CEO of NVIDIA."
}}

User:
{query}

Observation:
{observation}
"""