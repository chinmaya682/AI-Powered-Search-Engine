import json
from flask import Flask, render_template, request

app = Flask(__name__)

# Load documents
with open("documents.json", "r", encoding="utf-8") as file:
    docs = json.load(file)


@app.route("/", methods=["GET", "POST"])
def home():

    results = []

    if request.method == "POST":

        query = request.form["query"].strip()

        for doc in docs:

            # Count occurrences of the search term
            score = doc["content"].lower().count(query.lower())

            if score > 0:
                results.append((score, doc["title"]))

        # Sort by score (highest first)
        results.sort(reverse=True)

    return render_template(
        "index.html",
        results=results
    )


if __name__ == "__main__":
    app.run(debug=True)