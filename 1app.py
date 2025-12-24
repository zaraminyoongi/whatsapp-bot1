from flask import Flask, request
import requests
import os

app = Flask(__name__)

# ================================
# 🔴 PASTE YOUR REAL VALUES HERE
# ================================
ACCESS_TOKEN = "EAAiME8OJ2UcBQS95DowjfQg9EnsW6oZC1rA4r1yNt0WXOhvEn1ZBpZB22uU3ZAUE2yGH7OmagDoIve3YFK5Bw0mcf6zdE6jK15dMGb6baFQZBR4F8Wd3PvfwCilEGmBZAzzXYSgibSwzQLJczYfMUfDHS2P9MjabJX7Amd5UI8cwiBZBmGI8KXbkBlDDO8Wfdd6XpYH1Bp2TTZAqamp74GQGr2YbHf4TEVzN4mX9k35eXfMrfqP10VYNSQxQqGnaM6DfZCJZBcKUxCHAUutH7NlABUkAZDZD"
PHONE_NUMBER_ID = "964116543444811"

# ⚠️ MUST MATCH META VERIFY TOKEN
VERIFY_TOKEN = "test123"
# ================================


# ✅ REQUIRED FOR META WEBHOOK VERIFICATION
@app.route("/webhook", methods=["GET"])
def verify_webhook():
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return challenge, 200
    else:
        return "Verification failed", 403


# ✅ RECEIVE WHATSAPP MESSAGES
@app.route("/webhook", methods=["POST"])
def receive_message():
    data = request.json
    print("Incoming data:", data)

    try:
        message = data["entry"][0]["changes"][0]["value"]["messages"][0]["text"]["body"]
        sender = data["entry"][0]["changes"][0]["value"]["messages"][0]["from"]

        reply = "Hi 👋 This is my first WhatsApp bot reply!"
        send_message(sender, reply)

    except Exception as e:
        print("Error:", e)

    return "ok", 200


# ✅ SEND MESSAGE BACK TO WHATSAPP
def send_message(to, text):
    url = f"https://graph.facebook.com/v19.0/{PHONE_NUMBER_ID}/messages"
    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "text": {
            "body": text
        }
    }

    requests.post(url, json=payload, headers=headers)


# ✅ REQUIRED FOR RENDER
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)