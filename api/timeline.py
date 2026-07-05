from core.client import api_post


def get_timeline_feed(auth, max_id=None):
    data = {"pagination_source": "text_post_feed_threads"}
    if max_id:
        data["max_id"] = max_id
    return api_post(auth, "/feed/text_post_app_timeline/", data)
