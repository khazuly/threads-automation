from core.client import api_post


def like_post(auth, media_id):
    data = {
        "media_id": media_id,
        "_uid": auth.ds_user_id,
    }
    result = api_post(auth, f"/media/{media_id}_{auth.ds_user_id}/like/", data)
    return result and result.get("status") == "ok"


def unlike_post(auth, media_id):
    data = {
        "media_id": media_id,
        "_uid": auth.ds_user_id,
    }
    result = api_post(auth, f"/media/{media_id}_{auth.ds_user_id}/unlike/", data)
    return result and result.get("status") == "ok"
