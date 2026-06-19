from graphs.react_graph import graph

query = input(
    "Enter your question: "
)

result = graph.invoke(
    {
        "query": query,
        "iteration": 0
    }
)

print("\n===== FINAL ANSWER =====")
print(
    result.get(
        "answer",
        "No answer generated"
    )
)