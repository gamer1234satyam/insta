import json
import instaloader
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.after_request
def add_developer_credit(response):
    if response.content_type and "application/json" in response.content_type:
        try:
            data = response.get_json()
            if isinstance(data, dict):
                data["developer"] = "@cyberrax"
                response.set_data(json.dumps(data))
        except Exception:
            pass
    return response

L = instaloader.Instaloader()

@app.route("/api/instagram/profile", methods=["GET"])
def instagram_profile():
    username = request.args.get("username")
    if not username:
        return jsonify({"error": "Missing username parameter"}), 400
    try:
        profile = instaloader.Profile.from_username(L.context, username)
        data = {
            "username": profile.username,
            "user_id": profile.userid,
            "full_name": profile.full_name,
            "biography": profile.biography,
            "followers": profile.followers,
            "following": profile.followees,
            "posts": profile.mediacount,
            "profile_pic_url": profile.profile_pic_url,
            "is_private": profile.is_private,
            "is_verified": profile.is_verified,
            "external_url": profile.external_url
        }
        return jsonify(data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)