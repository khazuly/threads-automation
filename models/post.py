class ThreadPost:
    def __init__(self, raw):
        self.raw = raw
        self.pk = str(raw.get("pk") or raw.get("id", ""))
        self.code = raw.get("code", "")
        self.caption = self._extract_caption(raw)
        self.like_count = raw.get("like_count", 0)
        self.taken_at = raw.get("taken_at", 0)
        self.permalink = raw.get("permalink", "")
        self.user = raw.get("user", {}).get("username", "unknown")
        self.user_id = str(raw.get("user", {}).get("pk", ""))

        tpi = raw.get("text_post_app_info", {}) or {}
        self.reply_count = tpi.get("direct_reply_count", 0)
        self.repost_count = tpi.get("repost_count", 0)
        self.quote_count = tpi.get("quote_count", 0)
        self.is_reply = tpi.get("is_reply", False)

    def _extract_caption(self, raw):
        caption = raw.get("caption")
        if isinstance(caption, dict):
            return caption.get("text", "")
        return str(caption) if caption else ""

    @property
    def engagement_score(self):
        return self.like_count + self.reply_count * 2 + self.repost_count * 3

    def __repr__(self):
        return (
            f"@{self.user}: {self.caption[:60]}... "
            f"[{self.like_count} likes | {self.reply_count} replies]"
        )


def extract_posts_from_feed(raw):
    posts = []
    for item in raw.get("feed_items", []):
        thread = item.get("text_post_app_thread") or {}
        for ti in thread.get("thread_items", []):
            post_raw = ti.get("post", {})
            if post_raw:
                posts.append(ThreadPost(post_raw))
    return posts


def extract_posts_from_profile(raw):
    items = raw.get("items") or raw.get("medias") or []
    threads = raw.get("threads", [])
    posts = []
    for t in items if items else threads:
        if isinstance(t, dict):
            post_raw = t.get("post") or t
            posts.append(ThreadPost(post_raw))
    return posts
