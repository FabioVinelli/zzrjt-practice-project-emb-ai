"""Test the Watson sentiment analyzer."""
import unittest
from SentimentAnalysis.sentiment_analysis import sentiment_analyzer


class TestSentimentAnalyzer(unittest.TestCase):
    """Check the three sentiment classes and invalid input."""

    def test_sentiment_analyzer(self):
        """Check positive, negative and neutral labels."""
        for sentence, label in [
            ("I love working with Python", "SENT_POSITIVE"),
            ("I hate working with Python", "SENT_NEGATIVE"),
            ("I am neutral on Python", "SENT_NEUTRAL"),
        ]:
            with self.subTest(sentence=sentence):
                self.assertEqual(sentiment_analyzer(sentence)["label"], label)

    def test_invalid_input(self):
        """Check the IBM invalid input example."""
        self.assertEqual(sentiment_analyzer("as987da-6s2d aweadsa"),
                         {"label": None, "score": None})


if __name__ == "__main__":
    unittest.main()
