# 🏥 Hospital Game — Telegram Mini App

Игра-симулятор управления больницей внутри Telegram.

## Запуск локально
1. `pip install -r requirements.txt`
2. Скопируй `.env.example` → `.env`, вставь токен бота
3. `uvicorn app:app --reload --port 8000`
4. `ngrok http 8000` → URL в `.env` → `WEBAPP_URL`
5. `python bot.py`

## Стек
- FastAPI + aiogram + SQLite
- Telegram WebApp (HTML/JS)
