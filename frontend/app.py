import sys
import os

# Add project root to Python path
current_dir = os.path.dirname(__file__)
project_root = os.path.abspath(os.path.join(current_dir, ".."))
sys.path.insert(0, project_root)

import streamlit as st
from backend.news_api import fetch_news
from backend.reddit_api import fetch_reddit_posts
from backend.sentiment import analyze_sentiment
from backend.visualization import create_dataframe, sentiment_distribution, generate_wordcloud

st.set_page_config(page_title="Social Media Sentiment Analyzer", layout="wide", page_icon="📊")

st.title("📊 Social Media Sentiment Analyzer")
st.markdown("Analyze public sentiment on trending topics across News and Reddit")

st.sidebar.header("Settings")
platform = st.sidebar.selectbox("Select Platform", ["NewsAPI", "Reddit"])
keyword = st.text_input(f"Enter a keyword for {platform} (e.g., iPhone, Bitcoin, Tesla)")

if st.button("Analyze Sentiment"):

    with st.spinner(f"Fetching posts from {platform}..."):
        if platform == "NewsAPI":
            headlines = fetch_news(keyword)
        else:
            headlines = fetch_reddit_posts(keyword)

    if not headlines:
        st.error(f"No results found on {platform}. Check your API keys or try another keyword.")
    else:
        results = analyze_sentiment(headlines)
        df = create_dataframe(results)

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("📊 Sentiment Statistics")
            sentiment_counts = sentiment_distribution(df)
            st.bar_chart(sentiment_counts)

        with col2:
            st.subheader("☁️ Word Cloud")
            try:
                fig = generate_wordcloud(df["Headline"])
                st.pyplot(fig)
            except Exception as e:
                st.info("Not enough data to generate a word cloud.")

        st.subheader(f"📄 Top {len(df)} {platform} Posts & Sentiment")
        st.dataframe(df, use_container_width=True)

        # Insights metrics
        st.subheader("📈 Summary Insights")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Total Analyzed", len(df))
        m2.metric("Positive 🟢", sentiment_counts.get("Positive", 0))
        m3.metric("Negative 🔴", sentiment_counts.get("Negative", 0))
        m4.metric("Neutral ⚪", sentiment_counts.get("Neutral", 0))

        