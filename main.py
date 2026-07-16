import random
import os
from dotenv import load_dotenv
from telegram import Update, BotCommand
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

from flask import Flask
from threading import Thread

app_web = Flask('')

@app_web.route('/')
def home():
    return "Бот працює ✅"

def run():
    app_web.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

load_dotenv()
TOKEN = os.getenv("TOKEN")

games = [
    "Outward",
    "Outlast Trials",
    "Human Fall Flat",
    "Phasmophobia",
    "SIDE EFFECTS",
    "Propnight",
    "Don't Starve Together",
    "Scam Line",
    "Ready Or Not",
    "Kletka",
    "YAPYAP",
    "Party Animals",
    "Broforce"
]

async def set_commands(app):
    commands = [
        BotCommand("start", "Запустити бота"),
        BotCommand("game", "Випадкова гра"),
        BotCommand("list", "Список ігор"),
        BotCommand("add_game", "Додати гру"),
        BotCommand("remove_game", "Видалити гру"),
    ]
    await app.bot.set_my_commands(commands)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Привіт! Я бот для вибору гри 🎮\n\n"
        "/game — випадкова гра\n"
        "/list — список ігор\n"
        "/add_game Назва — додати гру\n"
        "/remove_game Назва — видалити гру"
    )

async def game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chosen_game = random.choice(games)
    await update.message.reply_text(f"🎮 Сьогодні граємо: {chosen_game}")

async def list_games(update: Update, context: ContextTypes.DEFAULT_TYPE):
    game_list = "\n".join(games)
    await update.message.reply_text(f"📜 Список ігор:\n{game_list}")

async def add_game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "❗ Напиши назву гри після команди\nПриклад: /add_game Minecraft"
        )
        return

    new_game = " ".join(context.args)
    if new_game in games:
        await update.message.reply_text("⚠️ Ця гра вже є у списку")
    else:
        games.append(new_game)
        await update.message.reply_text(f"✅ Гру додано: {new_game}")

async def remove_game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text(
            "❗ Напиши назву гри після команди\nПриклад: /remove_game Minecraft"
        )
        return

    game_to_remove = " ".join(context.args)
    if game_to_remove in games:
        games.remove(game_to_remove)
        await update.message.reply_text(f"🗑 Видалено: {game_to_remove}")
    else:
        await update.message.reply_text("⚠️ Такої гри немає у списку")

if __name__ == "__main__":
    keep_alive()

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("game", game))
    app.add_handler(CommandHandler("list", list_games))
    app.add_handler(CommandHandler("add_game", add_game))
    app.add_handler(CommandHandler("remove_game", remove_game))

    app.post_init = set_commands

    print("Бот запущений ✅")
    app.run_polling()