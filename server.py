"""Flask web application for Watson sentiment analysis."""
from flask import Flask, render_template, request
from SentimentAnalysis.sentiment_analysis import sentiment_analyzer

app = Flask("Sentiment Analyzer")


@app.route("/sentimentAnalyzer")
def sent_analyzer():
    """Return a formatted sentiment result or invalid input message."""
    result = sentiment_analyzer(request.args.get("textToAnalyze"))
    label = result["label"]
    score = result["score"]
    if label is None:
        return "Invalid input! Try again."
    return (
        f"The given text has been identified as "
        f"{label.split('_')[1]} with a score of {score}."
    )


@app.route("/")
def render_index_page():
    """Render the application interface."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
