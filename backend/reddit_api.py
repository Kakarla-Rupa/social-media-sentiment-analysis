import praw
import os
from dotenv import load_dotenv

load_dotenv()

def fetch_reddit_posts(keyword, limit=50):
    reddit = praw.Reddit(
        client_id=os.getenv("REDDIT_CLIENT_ID"),
        client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
        user_agent=os.getenv("REDDIT_USER_AGENT")
    )
    
    posts = []
    try:
        for submission in reddit.subreddit("all").search(keyword, limit=limit):
            posts.append(submission.title)
    except Exception as e:
        print(f"Error fetching Reddit posts: {e}")
        
    return posts
