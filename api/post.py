import random
import json as json_mod
import urllib.parse
from core.client import API_BASE, default_headers, USER_AGENT
import urllib.request
import urllib.error


def _make_post(auth, text, upload_id, device_id, extra=None):
    body = {
        "publish_mode": "text_post",
        "text_post_app_info": {"reply_control": 0},
        "timezone_offset": "0",
        "source_type": "4",
        "_uid": auth.ds_user_id,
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
    if extra:
        body["text_post_app_info"].update(extra)

    payload = urllib.parse.urlencode({
        "signed_body": "SIGNATURE." + json_mod.dumps(body, separators=(",", ":")),
    }).encode()

    url = API_BASE + "/media/configure_text_only_post/"
    headers = default_headers(auth)
    headers["Content-Type"] = "application/x-www-form-urlencoded; charset=UTF-8"

    req = urllib.request.Request(url, data=payload, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json_mod.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        err = e.read().decode("utf-8", errors="replace")
        raise Exception(f"HTTP {e.code}: {err}")


def post_thread(auth, text):
    upload_id = str(random.randint(10**13, 10**14 - 1))
    device_id = "android-" + format(random.randint(0, 10**24), "36")
    return _make_post(auth, text, upload_id, device_id)


def reply_to_thread(auth, text, reply_to_media_id):
    upload_id = str(random.randint(10**13, 10**14 - 1))
    device_id = "android-" + format(random.randint(0, 10**24), "36")
    return _make_post(auth, text, upload_id, device_id, {"reply_id": reply_to_media_id})
