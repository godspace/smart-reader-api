from flask import Flask, request, Response
from flask_cors import CORS
import requests
import os

# Инициализируем приложение
app = Flask(__name__)

# РАЗРЕШАЕМ ЗАПРОСЫ С ЛЮБЫХ САЙТОВ (в том числе с твоего GitHub Pages)
CORS(app) 

# Ключ Яндекса будет браться из секретных настроек Vercel
YANDEX_API_KEY = os.environ.get("YANDEX_API_KEY")

@app.route('/synthesize', methods=['POST'])
def synthesize():
    data = request.get_json()
    text = data.get('text', '')
    voice = data.get('voice', 'filipp')

    url = 'https://tts.api.cloud.yandex.net/speech/v1/tts:synthesize'
    headers = {
        'Authorization': f'Api-Key {YANDEX_API_KEY}',
    }
    payload = {
        'text': text,
        'voice': voice,
        'format': 'mp3',
        'sampleRateHertz': 48000,
    }

    try:
        yandex_response = requests.post(url, headers=headers, data=payload)
        
        if yandex_response.status_code == 200:
            # Отдаем аудиофайл обратно в браузер
            return Response(yandex_response.content, mimetype='audio/mpeg')
        else:
            return Response(f"Ошибка Яндекса: {yandex_response.text}", status=yandex_response.status_code)
            
    except Exception as e:
        return Response(f"Внутренняя ошибка сервера: {str(e)}", status=500)

# В Vercel НЕ НУЖНО писать app.run(). Vercel сам запускает объект app.