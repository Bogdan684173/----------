
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
AI_API_KEY = os.getenv("AI_API_KEY")
GAME_URL = os.getenv("GAME_URL")

if not BOT_TOKEN:
    raise ValueError("Не знайдено BOT_TOKEN у файлі .env")
