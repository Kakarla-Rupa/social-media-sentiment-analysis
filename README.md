# 📰 News Sentiment Analyzer

A real-time sentiment analysis tool that fetches news articles based on keywords and analyzes public sentiment using Natural Language Processing (NLP).

## 🚀 Features
- **Real-Time Data**: Fetches latest news articles using NewsAPI.
- **Sentiment Analysis**: Uses VADER sentiment analysis to categorize headlines as Positive, Negative, or Neutral.
- **Visualization**: 
  - Dynamic bar charts for sentiment distribution.
  - Word clouds for visualizing common terms.
  - Detailed data table with individual sentiment scores.
- **Interactive UI**: Built with Streamlit for a smooth and responsive experience.

## 🛠️ Tech Stack
- **Frontend**: [Streamlit](https://streamlit.io/)
- **Backend**: [Python](https://www.python.org/)
- **Sentiment Analysis**: [VADER Sentiment](https://github.com/cjhutto/vaderSentiment)
- **Data Handling**: [Pandas](https://pandas.pydata.org/)
- **Visuals**: [Matplotlib](https://matplotlib.org/), [WordCloud](https://github.com/amueller/word_cloud)

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd news-sentiment-analyzer
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # Windows
   # or
   source venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up API Key:**
   Create a `.env` file in the root directory and add your NewsAPI key:
   ```env
   NEWS_API_KEY=your_news_api_key_here
   ```

5. **Run the application:**
   ```bash
   streamlit run frontend/app.py
   ```

## 📝 Usage
1. Enter a keyword (e.g., "AI", "Technology", "iPhone").
2. Click **Analyze Sentiment**.
3. View the sentiment breakdown, word cloud, and detailed analysis table.

## 🤝 Contributing
Feel free to fork this project and submit pull requests. For major changes, please open an issue first to discuss what you would like to change.

## 📄 License
MIT
