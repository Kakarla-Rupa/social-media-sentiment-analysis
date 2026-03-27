import requests
from config import NEWS_API_KEY

def fetch_news(keyword, page_size=50):
    url = "https://newsapi.org/v2/everything"
    
    params = {
        "q": keyword,
        "apiKey": NEWS_API_KEY,
        "language": "en",
        "pageSize": page_size
    }
    
    response = requests.get(url, params=params)
    data = response.json()
    
    articles = []
    
    if data["status"] == "ok":
        for article in data["articles"]:
            if article["title"]:
                articles.append(article["title"])
    
    return articles