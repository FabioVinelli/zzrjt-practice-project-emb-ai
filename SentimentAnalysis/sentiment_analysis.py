"""Perform sentiment analysis using Watson NLP."""
import requests


def sentiment_analyzer(text_to_analyse):
    """Return the document sentiment label and score."""
    url = (
        "https://sn-watson-sentiment-bert.labs.skills.network/"
        "v1/watson.runtime.nlp.v1/NlpService/SentimentPredict"
    )
    headers = {
        "grpc-metadata-mm-model-id":
            "sentiment_aggregated-bert-workflow_lang_multi_stock"
    }
    invalid = {"label": None, "score": None}
    response = requests.post(
        url, headers=headers,
        json={"raw_document": {"text": text_to_analyse}}, timeout=30
    )
    if response.status_code != 200:
        return invalid
    body = response.json()
    sentiment = body.get("documentSentiment") if isinstance(body, dict) else None
    if not isinstance(sentiment, dict):
        return invalid
    return {"label": sentiment.get("label"), "score": sentiment.get("score")}
