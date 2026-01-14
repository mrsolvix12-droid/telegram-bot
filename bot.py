from flask import Flask, request
import requests

TOKEN = "8248873086:AAGJMwy6wx19tO-PaFtSPg4XGJLkNprTfJ8"
URL = f"https://api.telegram.org/bot{TOKEN}"

app = Flask(__name__)

def send_message(chat_id, text):
    requests.post(f"{URL}/sendMessage", json={
        "chat_id": chat_id,
        "text": text
    })

@app.route("/", methods=["POST"])
def webhook():
    data = request.get_json()

    if "message" in data:
        chat_id = data["message"]["chat"]["id"]
        text = data["message"].get("text", "")

        if text.lower() == "hi":
            send_message(chat_id, "Hello 👋 I am an auto bot")
        elif "help" in text.lower():
            send_message(chat_id, "How can I help you? 🤖")

    return "ok"

if __name__ == "__main__":
    app.run()