
import asyncio
import logging

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import (
    Message,
    ReplyKeyboardMarkup,
    KeyboardButton
)

from config import BOT_TOKEN

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# Головне меню
main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🎮 Грати")],
        [
            KeyboardButton(text="👤 Мій профіль"),
            KeyboardButton(text="🏝 Мій острів")
        ],
        [
            KeyboardButton(text="🎒 Інвентар"),
            KeyboardButton(text="📜 Щоденне завдання")
        ],
        [
            KeyboardButton(text="🏆 Рейтинг"),
            KeyboardButton(text="⚙️ Налаштування")
        ],
        [KeyboardButton(text="❓ Допомога")]
    ],
    resize_keyboard=True
)


# Команда /start
@dp.message(Command("start"))
async def start_command(message: Message):
    await message.answer(
        "🌴 Вітаю у світі Island Survival!\n\n"
        "Я твій особистий провідник на острові.\n"
        "Допоможу збирати ресурси, будувати споруди "
        "та досліджувати нові території!\n\n"
        "Готовий до пригод? 🏝",
        reply_markup=main_keyboard
    )


# Команда /help
@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer(
        "📚 Команди Island Survival:\n\n"
        "/start — головне меню\n"
        "/help — допомога\n"
        "/profile — профіль\n"
        "/island — мій острів\n"
        "/inventory — інвентар\n"
        "/daily — щоденне завдання\n"
        "/leaderboard — рейтинг\n"
        "/game — запустити гру"
    )


# Профіль
@dp.message(Command("profile"))
@dp.message(F.text == "👤 Мій профіль")
async def profile_command(message: Message):
    await message.answer(
        f"👤 Твій профіль\n\n"
        f"Telegram ID: {message.from_user.id}\n"
        f"Ім'я: {message.from_user.first_name}\n"
        f"Рівень: 1\n"
        f"Досвід: 0 XP\n"
        f"Монети: 100 🪙"
    )


# Острів
@dp.message(Command("island"))
@dp.message(F.text == "🏝 Мій острів")
async def island_command(message: Message):
    await message.answer(
        "🏝 Твій острів\n\n"
        "🌴 Рівень острова: 1\n"
        "🏡 Будівлі: 0\n"
        "🪵 Деревина: 20\n"
        "🪨 Камінь: 10"
    )


# Інвентар
@dp.message(Command("inventory"))
@dp.message(F.text == "🎒 Інвентар")
async def inventory_command(message: Message):
    await message.answer(
        "🎒 Твій інвентар:\n\n"
        "🪵 Деревина: 20\n"
        "🪨 Камінь: 10\n"
        "🍎 Їжа: 5\n"
        "💧 Вода: 5\n"
        "🪙 Монети: 100"
    )


# Щоденне завдання
@dp.message(Command("daily"))
@dp.message(F.text == "📜 Щоденне завдання")
async def daily_command(message: Message):
    await message.answer(
        "📜 Щоденне завдання:\n\n"
        "🪵 Збери 10 одиниць деревини!\n\n"
        "🎁 Нагорода: 50 монет"
    )


# Рейтинг
@dp.message(Command("leaderboard"))
@dp.message(F.text == "🏆 Рейтинг")
async def leaderboard_command(message: Message):
    await message.answer(
        "🏆 Рейтинг Island Survival\n\n"
        "🥇 1. Мандрівник — рівень 10\n"
        "🥈 2. Дослідник — рівень 7\n"
        "🥉 3. Будівельник — рівень 5\n\n"
        "Це демонстраційний рейтинг."
    )


# Налаштування
@dp.message(Command("settings"))
@dp.message(F.text == "⚙️ Налаштування")
async def settings_command(message: Message):
    await message.answer(
        "⚙️ Налаштування\n\n"
        "Незабаром тут можна буде змінити "
        "ім'я персонажа та сповіщення."
    )


# Запуск гри
@dp.message(Command("game"))
@dp.message(F.text == "🎮 Грати")
async def game_command(message: Message):
    from config import GAME_URL
    from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

    if GAME_URL:
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="🎮 ВІДКРИТИ ISLAND SURVIVAL",
                        web_app=WebAppInfo(url=GAME_URL)
                    )
                ]
            ]
        )
        await message.answer(
            "🚀 Час вирушати в пригоду!",
            reply_markup=keyboard
        )
    else:
        await message.answer(
            "🏝 Гра поки розробляється!\n"
            "Незабаром тут з'явиться можливість "
            "відкрити Island Survival."
        )


# Допомога через кнопку
@dp.message(F.text == "❓ Допомога")
async def help_button(message: Message):
    await help_command(message)


# Звичайні повідомлення
@dp.message(F.text)
async def chat_handler(message: Message):
    text = message.text.lower()

    if any(word in text for word in ["привіт", "вітаю", "хай"]):
        answer = "Привіт, мандрівнику! 🌴 Як справи? Готовий до пригод?"

    elif "анекдот" in text or "жарт" in text:
        answer = "Чому пальма не ходить до спортзалу? Бо вона вже росте! 😂"

    elif "деревин" in text:
        answer = "🪵 Деревину можна отримати, збираючи дерева на острові!"

    elif "камін" in text:
        answer = "🪨 Камінь можна знаходити під час дослідження острова!"

    elif "хатин" in text or "будів" in text:
        answer = "🏡 Для будівництва потрібні ресурси. Перевір свій інвентар!"

    elif "справ" in text:
        answer = "У мене все чудово! 🌴 На острові сьогодні чудова погода!"

    else:
        answer = (
            "Цікаво! 😁 Розкажи більше.\n"
            "Я твій провідник у світі Island Survival!"
        )

    await message.answer(answer)


# Запуск бота
async def main():
    print("🌴 Island Survival Bot запускається...")

    await bot.delete_webhook(drop_pending_updates=True)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

