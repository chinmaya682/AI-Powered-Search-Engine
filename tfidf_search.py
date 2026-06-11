import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

with open("documents.json", "r", encoding="utf-8") as file:
    documents = json.load(file)

texts = [doc["content"] for doc in documents]

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(texts)

query = input("Search: ")

query_vector = vectorizer.transform([query])

scores = cosine_similarity(query_vector, tfidf_matrix)[0]

results = []

for i, score in enumerate(scores):
    results.append((score, documents[i]["title"]))

results.sort(reverse=True)

print("\nRanked Results:")

for score, title in results:
    if score > 0:
        print(f"{title} -> {score:.3f}")