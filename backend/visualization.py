import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

def create_dataframe(results):
    return pd.DataFrame(results, columns=["Headline", "Sentiment", "Score"])

def sentiment_distribution(df):
    return df["Sentiment"].value_counts()

def generate_wordcloud(text_series):
    text = " ".join(text_series)
    wc = WordCloud(width=800, height=400, background_color="white").generate(text)

    fig, ax = plt.subplots()
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")

    return fig