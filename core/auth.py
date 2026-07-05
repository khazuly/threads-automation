import json
import base64

COOKIES_FILE = "cookies.json"


def load_cookies(path=COOKIES_FILE):
    with open(path) as f:
        return json.load(f)


def get_cookie_value(cookies, name):
    for c in cookies:
        if c["name"] == name:
            return c["value"]
    return None


def build_bearer_token(sessionid, ds_user_id):
    data = json.dumps(
        {"ds_user_id": ds_user_id, "sessionid": sessionid},
        separators=(",", ":"),
    )
    return "IGT:2:" + base64.b64encode(data.encode()).decode()


class Auth:
    def __init__(self, cookies_file=COOKIES_FILE):
        self.cookies = load_cookies(cookies_file)
        self.sessionid = get_cookie_value(self.cookies, "sessionid")
        self.csrftoken = get_cookie_value(self.cookies, "csrftoken")
        self.ds_user_id = get_cookie_value(self.cookies, "ds_user_id")
        self.ig_did = get_cookie_value(self.cookies, "ig_did")
        self.mid = get_cookie_value(self.cookies, "mid")

        if not all([self.sessionid, self.csrftoken, self.ds_user_id]):
            raise ValueError(
                "Missing required cookies: sessionid, csrftoken, ds_user_id"
            )

        self.bearer = build_bearer_token(self.sessionid, self.ds_user_id)
