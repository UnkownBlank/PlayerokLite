from flask import Flask, render_template, request, jsonify
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
BOT_TOKEN = os.getenv('BOT_TOKEN')
ADMIN_CHAT_ID = os.getenv('ADMIN_CHAT_ID')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/send-question', methods=['POST'])
def send_question():
    try:
        data = request.json
        name = data.get('name', 'Аноним')
        email = data.get('email', 'Не указан')
        question = data.get('question', '')
        
        if not question:
            return jsonify({'error': 'Вопрос не может быть пустым'}), 400
        
        message = f"Новый вопрос с сайта:\n\n"
        message += f"Имя: {name}\n"
        message += f"Email: {email}\n"
        message += f"Вопрос: {question}"
        
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        payload = {
            'chat_id': ADMIN_CHAT_ID,
            'text': message,
            'parse_mode': 'HTML'
        }
        
        response = requests.post(url, json=payload)
        
        if response.status_code == 200:
            return jsonify({'success': True, 'message': 'Вопрос отправлен!'})
        else:
            return jsonify({'error': 'Ошибка отправки'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
