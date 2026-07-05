from core.client import api_get


def search_top_posts(auth, query, count=30):
    params = {"q": query, "count": str(count)}
    return api_get(auth, "/text_feed/search/", params)
