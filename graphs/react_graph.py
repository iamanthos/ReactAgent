from langgraph.graph import (
    StateGraph,
    END
)

from state.agent_state import (
    AgentState
)

from agents.reasoner import (
    reasoner_node
)

from agents.executor import (
    executor_node
)

builder = StateGraph(
    AgentState
)

builder.add_node(
    "reasoner",
    reasoner_node
)

builder.add_node(
    "executor",
    executor_node
)

builder.set_entry_point(
    "reasoner"
)

builder.add_edge(
    "reasoner",
    "executor"
)

builder.add_edge(
    "executor",
    END
)

graph = builder.compile()