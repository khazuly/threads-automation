from api.like import like_post
from api.post import reply_to_thread
from services.ai_comment import AICommenter
from services.scraper import scrape_all
from utils.helpers import delay, truncate

from config import ACTION_INTERVAL_SECONDS, MAX_POSTS_TOTAL


def run_engagement_loop(auth):
    print("=" * 60)
    print("  THREADS AUTO ENGAGEMENT")
    print("=" * 60)

    posts = scrape_all(auth, max_posts=MAX_POSTS_TOTAL)

    if not posts:
        print("Tidak ada postingan ditemukan.")
        return

    print(f"\nTop {min(5, len(posts))} postingan dengan engagement tertinggi:")
    for i, p in enumerate(posts[:5], 1):
        print(f"  {i}. {p}")

    ai = AICommenter()
    sukses_like = 0
    sukses_reply = 0

    for idx, post in enumerate(posts, 1):
        print(f"\n[{idx}/{len(posts)}] @{post.user}: {truncate(post.caption)}")

        try:
            if like_post(auth, post.pk):
                sukses_like += 1
                print(f"  [LIKE] Berhasil")
            else:
                print(f"  [LIKE] Gagal")
        except Exception as e:
            print(f"  [LIKE] Error: {e}")

        delay(ACTION_INTERVAL_SECONDS)

        try:
            komentar = ai.generate(post.caption, post.user)
            print(f"  [AI] {truncate(komentar, 80)}")

            result = reply_to_thread(auth, komentar, post.pk)
            if result and result.get("status") == "ok":
                sukses_reply += 1
                print(f"  [REPLY] Terkirim")
            else:
                print(f"  [REPLY] Gagal: {result}")
        except Exception as e:
            print(f"  [REPLY] Error: {e}")

        if idx < len(posts):
            delay(ACTION_INTERVAL_SECONDS)

    print("\n" + "=" * 60)
    print(f"  SELESAI! Like: {sukses_like}, Reply: {sukses_reply}")
    print("=" * 60)
