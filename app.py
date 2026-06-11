import json

# Load documents
with open("documents.json", "r", encoding="utf-8") as file:
    docs = json.load(file)

# Build index
index = {}

for doc in docs:
    words = doc["content"].lower().split()

    for word in words:
        if word not in index:
            index[word] = []

        # Avoid duplicate document IDs
        if doc["id"] not in index[word]:
            index[word].append(doc["id"])

# Search
query = input("Search: ").lower()

if query in index:
    print("\nResults:")

    for doc_id in index[query]:
        for doc in docs:
            if doc["id"] == doc_id:
                print(doc["title"])
else:
    print("No results found.")