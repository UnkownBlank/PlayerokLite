from flask import Flask, request, jsonify, send_from_directory
import requests

app = Flask(__name__)

TELEGRAM_TOKEN = "7758429303:AAEXJnMUmwK-flKlCaNZyfPMe9Gl_Prp7Fg"
CHAT_ID = "7163382600"

@app.route("/")
def index():
    return send_from_directory(".", "index.html")  # ищет рядом с app.py

@app.route("/send_question", methods=["POST"])
def send_question():
    try:
        data = request.get_json()  # читаем JSON, а не form-data
        name = data.get("name")
        email = data.get("email")
        question = data.get("question")

        text = (
            f"📩 Новый вопрос с сайта\n\n"
            f"👤 Имя: {name}\n"
            f"📧 Email: {email}\n"
            f"❓ Вопрос:\n{question}"
        )

        url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
        response = requests.post(url, json={"chat_id": CHAT_ID, "text": text})

        if response.status_code == 200:
            return jsonify({"success": True, "message": "Вопрос отправлен!"})
        else:
            return jsonify({"success": False, "error": "Ошибка отправки"}), 500

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
