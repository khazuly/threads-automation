# Threads Automation

Bot auto-engagement untuk Threads (by Instagram/Meta) pake API private Instagram. Scrape for-you timeline, like postingan populer, dan balas pake komentar AI.

## Fitur

- Scrape for-you feed dengan pagination
- Like postingan otomatis
- Generate balasan kontekstual pake AI (GPT-4o Mini via khazai)
- Ranking berdasarkan engagement (likes + replies + reposts)
- Deduplikasi antar halaman
- Interval dan batch size bisa diatur
- Pure Python stdlib (`urllib`) — tanpa dependensi HTTP eksternal

## Requirements

- Python 3.10+
- Library `khazai`
- Session cookies Threads (diekspor sebagai `cookies.json`)

## Setup

```bash
pip install khazai
```

### Cookies

Ekspor session cookies Threads/Instagram ke `cookies.json`. Cookie yang dibutuhkan:

| Cookie | Keterangan |
|--------|------------|
| `sessionid` | Token session |
| `csrftoken` | Token CSRF |
| `ds_user_id` | ID user numeric |

File berupa array objek cookie dengan field `name` dan `value` (format standar Netscape dari ekstensi browser).

## Penggunaan

```bash
python main.py
```

Bot bakal:
1. Scrape 3 halaman for-you feed
2. Ranking postingan berdasarkan skor engagement (likes + replies*2 + reposts*3)
3. Like tiap postingan
4. Generate dan kirim balasan pake AI
5. Nunggu 12 detik antar aksi (bisa diatur)

## Konfigurasi

Edit `config.py`:

| Variable | Default | Keterangan |
|----------|---------|------------|
| `MAX_POSTS_TOTAL` | `10` | Maksimal postingan yang diproses |
| `ACTION_INTERVAL_SECONDS` | `12` | Jeda antar aksi (detik) |
| `LINK_PRODUK` | `khhazulys.vercel.app` | Link yang disisipkan di komentar |
| `AI_MODEL` | `gpt` | Alias model AI (ke `openai/gpt-4o-mini`) |
| `SYSTEM_PROMPT` | *(lihat file)* | Prompt kepribadian AI |

## Struktur Project

```
threads-automation/
├── main.py                  # Entry point CLI
├── config.py                # Konfigurasi
├── cookies.json             # Session cookies
├── requirements.txt         # Dependensi
├── core/
│   ├── auth.py              # Load cookies & bikin Bearer token
│   └── client.py            # Pembungkus urllib GET/POST
├── api/
│   ├── timeline.py          # Ambil for-you feed
│   ├── like.py              # Like/unlike endpoint
│   └── post.py              # Post & reply endpoint
├── models/
│   └── post.py              # Model ThreadPost & parser
├── services/
│   ├── scraper.py           # Scrape multi-page timeline
│   ├── ai_comment.py        # Generate komentar AI
│   └── engagement.py        # Loop orkestrasi
└── utils/
    └── helpers.py           # Utility delay & truncate
```

## Endpoint API yang Ditemukan

| Endpoint | Method | Fungsi |
|----------|--------|--------|
| `/feed/text_post_app_timeline/` | POST | Ambil for-you timeline |
| `/media/{pk}_{uid}/like/` | POST | Like postingan |
| `/media/{pk}_{uid}/unlike/` | POST | Unlike postingan |
| `/media/configure_text_only_post/` | POST | Bikin post atau reply |

### Autentikasi

Semua request pake Bearer token: `IGT:2:{base64({ds_user_id, sessionid})}`. Ga perlu login — session cookies aja cukup.

### Endpoint yang Sudah Pensiu

| Endpoint | Method | Status |
|----------|--------|--------|
| `/text_feed/search/` | GET | Balikin 404 HTML (udah dipensiunin Meta) |
| Search via REST API | — | Pake GraphQL di `www.threads.net/api/graphql` dengan `doc_id` yang rotasi |

## Catatan

- Endpoint search udah dipensiunin Meta. Cuma discovery via timeline yang masih work di REST API.
- `view_count` ga diekspos di response API.
- Hitungan reply ada di `text_post_app_info.direct_reply_count`.
- Pagination timeline pake `next_max_id` / `more_available`.
