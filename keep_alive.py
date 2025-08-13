# from flask import Flask
# from threading import Thread

# app = Flask(__name__)

# @app.route('/')
# def home():
#     return "🛒 Бот списка покупок работает!"


# def run():
#     try:
#         app.run(host='0.0.0.0', port=8080)
#     except Exception as e:
#         print(f"🚨 Ошибка сервера: {e}")
#         # Автоперезапуск через 60 сек
#         import time
#         time.sleep(60)
#         run()

#keep_alive.py
from flask import Flask
from threading import Thread
import os

app = Flask('')

@app.route('/')
def home():
    return "Бот жив!" # Или что-то более информативное

def run():
# # Replit по умолчанию использует переменную окружения PORT для веб-серверов
  port = int(os.environ.get('PORT', 8080))
  app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run)
    t.start()

#from flask import Flask
#from threading import Thread
#import os
#import time

#app = Flask(__name__)

#@app.route('/')
#def home():
  #  return "Бот активен! Последний $пинг: " + time.ctime()

#def run():
   # app.run(host='0.0.0.0', port=8080)

#def keep_alive():
  #  t = Thread(target=run)
  #  t.daemon = True  # Фоновый поток
   # t.start()