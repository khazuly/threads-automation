from api.timeline import get_timeline_feed
from models.post import extract_posts_from_feed


def scrape_timeline(auth, limit=30, min_likes=3):
    print("[SCRAPE] Ambil for-you feed...")
    raw = get_timeline_feed(auth)
    posts = extract_posts_from_feed(raw)

    active_posts = [p for p in posts if not p.is_reply and p.like_count >= min_likes]
    print(f"  -> {len(posts)} total, {len(active_posts)} non-reply (likes >= {min_likes})")
    return active_posts[:limit]


def scrape_timeline_pages(auth, pages=3, limit=30, min_likes=3):
    all_posts = []
    seen = set()
    max_id = None

    for page in range(pages):
        print(f"[SCRAPE] For-you feed halaman {page + 1}...")
        raw = get_timeline_feed(auth, max_id)
        posts = extract_posts_from_feed(raw)

        for p in posts:
            if p.pk not in seen and not p.is_reply and p.like_count >= min_likes:
                all_posts.append(p)
                seen.add(p.pk)

        max_id = raw.get("next_max_id")
        if not max_id or raw.get("more_available") == False:
            break

    all_posts.sort(key=lambda p: p.engagement_score, reverse=True)
    print(f"[SCRAPE] Total {len(all_posts)} postingan (sort by engagement)")
    return all_posts[:limit]


def scrape_all(auth, max_posts=30):
    return scrape_timeline_pages(auth, pages=3, limit=max_posts, min_likes=1)
