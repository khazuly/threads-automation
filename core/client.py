import json
import urllib.request
import urllib.parse
import urllib.error

API_BASE = "https://i.instagram.com/api/v1"
USER_AGENT = "Barcelona 289.0.0.77.109 Android"


def default_headers(auth):
    return {
        "User-Agent": USER_AGENT,
        "Authorization": f"Bearer {auth.bearer}",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "x-csrftoken": auth.csrftoken,
        "x-ig-app-id": "3419628305025917",
        "Accept": "*/*",
        "Accept-Language": "en-US,en;q=0.9",
        "Origin": "https://www.threads.net",
        "Sec-Fetch-Site": "same-origin",
    }


def api_get(auth, path, params=None):
    url = API_BASE + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    headers = default_headers(auth)
    req = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise Exception(f"HTTP {e.code}: {body}")


def api_post(auth, path, data):
    url = API_BASE + path
    payload = urllib.parse.urlencode(data).encode()
    headers = default_headers(auth)
    req = urllib.request.Request(url, data=payload, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise Exception(f"HTTP {e.code}: {body}")
