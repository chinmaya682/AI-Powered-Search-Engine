# Related Topics Graph

graph = {
    "machine learning": [
        "deep learning",
        "ai"
    ],

    "deep learning": [
        "transformers"
    ],

    "ai": [
        "machine learning",
        "neural networks"
    ],

    "data science": [
        "statistics",
        "machine learning"
    ]
}

# Get user input
query = input("Enter topic: ").lower()

# Show related topics
if query in graph:
    print("\nRelated Topics:")

    for topic in graph[query]:
        print("-", topic)

else:
    print("No related topics found.")