from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def analyze_sentiment(text_list):
    results = []

    for text in text_list:
        score = analyzer.polarity_scores(text)["compound"]

        if score >= 0.05:
            sentiment = "Positive"
        elif score <= -0.05:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"

        results.append((text, sentiment, score))

    return results