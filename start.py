from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

ROBLOX_BASE = "https://groups.roblox.com/v1/groups"

@app.route("/RobloxGroupBan", methods=["POST"])
def roblox_group_ban():
    data = request.get_json(force=True)
    api_key = data.get("apiKey")
    group_id = data.get("groupId")
    user_id = data.get("userId")

    if not api_key or not group_id or not user_id:
        return jsonify({"error": "Missing apiKey, groupId, or userId"}), 400

    url = f"{ROBLOX_BASE}/{group_id}/bans/{user_id}"
    headers = {"x-api-key": api_key, "Content-Type": "application/json"}
    resp = requests.post(url, headers=headers)

    return jsonify({
        "status": resp.status_code,
        "response": resp.json() if resp.content else {}
    }), resp.status_code


@app.route("/RobloxGroupUnBan", methods=["POST"])
def roblox_group_unban():
    data = request.get_json(force=True)
    api_key = data.get("apiKey")
    group_id = data.get("groupId")
    user_id = data.get("userId")

    if not api_key or not group_id or not user_id:
        return jsonify({"error": "Missing apiKey, groupId, or userId"}), 400

    url = f"{ROBLOX_BASE}/{group_id}/bans/{user_id}"
    headers = {"x-api-key": api_key, "Content-Type": "application/json"}
    resp = requests.delete(url, headers=headers)

    return jsonify({
        "status": resp.status_code,
        "response": resp.json() if resp.content else {}
    }), resp.status_code


@app.route("/RobloxGroupGetBans", methods=["POST"])
def roblox_group_get_bans():
    data = request.get_json(force=True)
    api_key = data.get("apiKey")
    group_id = data.get("groupId")

    if not api_key or not group_id:
        return jsonify({"error": "Missing apiKey or groupId"}), 400

    url = f"{ROBLOX_BASE}/{group_id}/bans"
    headers = {"x-api-key": api_key, "Content-Type": "application/json"}
    resp = requests.get(url, headers=headers)

    if resp.status_code == 200 and resp.content:
        data = resp.json()
        user_ids = [entry["user"]["userId"] for entry in data.get("data", [])]
        return jsonify({"status": resp.status_code, "bannedUserIds": user_ids}), 200

    return jsonify({"status": resp.status_code, "response": resp.json() if resp.content else {}}), resp.status_code


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
