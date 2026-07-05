import json
import base64
import random
import time
import uuid
import urllib.request
import urllib.parse

COOKIES_FILE = "cookies.json"
API_BASE = "https://i.instagram.com/api/v1"
POST_URL = API_BASE + "/media/configure_text_only_post/"
USER_AGENT = "Barcelona 289.0.0.77.109 Android"


def load_cookies(path=COOKIES_FILE):
    with open(path) as f:
        return json.load(f)


def get_cookie_value(cookies, name):
    for c in cookies:
        if c["name"] == name:
            return c["value"]
    return None


def build_bearer_token(sessionid, ds_user_id):
    data = json.dumps({"ds_user_id": ds_user_id, "sessionid": sessionid}, separators=(",", ":"))
    return "IGT:2:" + base64.b64encode(data.encode()).decode()


def post_to_threads(text, reply_control=0):
    cookies = load_cookies()

    sessionid = get_cookie_value(cookies, "sessionid")
    csrftoken = get_cookie_value(cookies, "csrftoken")
    ds_user_id = get_cookie_value(cookies, "ds_user_id")
    ig_did = get_cookie_value(cookies, "ig_did")

    if not all([sessionid, csrftoken, ds_user_id]):
        raise ValueError("Missing required cookies: sessionid, csrftoken, ds_user_id")

    bearer = build_bearer_token(sessionid, ds_user_id)
    device_id = "android-" + format(random.randint(0, 10**24), "36")
    upload_id = str(random.randint(10**13, 10**14 - 1))

    body_data = {
        "publish_mode": "text_post",
        "text_post_app_info": {
            "reply_control": reply_control,
        },
        "timezone_offset": str(-int(time.timezone / 60)),
        "source_type": "4",
        "_uid": ds_user_id,
        "device_id": device_id,
        "caption": text,
        "upload_id": upload_id,
        "device": {
            "manufacturer": "samsung",
            "model": "SM-N976N",
            "android_version": 25,
            "android_release": "7.1.2",
        },
    }

    payload = urllib.parse.urlencode({
        "signed_body": "SIGNATURE." + json.dumps(body_data, separators=(",", ":")),
    }).encode()

    headers = {
        "User-Agent": USER_AGENT,
        "Authorization": f"Bearer {bearer}",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "x-csrftoken": csrftoken,
        "x-ig-app-id": "3419628305025917",
        "x-ig-android-id": device_id,
        "Origin": "https://www.threads.net",
        "Accept": "*/*",
        "Accept-Language": "en-US,en;q=0.9",
        "Sec-Fetch-Site": "same-origin",
    }

    req = urllib.request.Request(POST_URL, data=payload, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            result = json.loads(resp.read().decode("utf-8"))
            if result.get("status") == "ok":
                print("Post berhasil!")
                print("Media ID:", result.get("media", {}).get("pk", result.get("media", {}).get("id")))
                return result
            else:
                print("Gagal:", result)
                return result
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        print(f"HTTP {e.code}: {body}")
        return None
    except urllib.error.URLError as e:
        print(f"Network error: {e.reason}")
        return None


if __name__ == "__main__":
    import sys
    text = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "Hello from Python urllib!"
    print(f"Posting: {text}")
    post_to_threads(text)
