# bot_transition.py
import telebot
import sqlite3
import os
import time

TOKEN = "8066324399:AAGI62f80HfEHaaybDUT4Wa4j_dJBRNc8pI"
SITE_URL = "https://netzy7.great-site.net"
DB_PATH = "bot.db"  # путь к твоей базе данных (та же, что у основного бота)

bot = telebot.TeleBot(TOKEN)

def get_current_bot():
    """Получает имя текущего активного бота из БД"""
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT username FROM current_bot WHERE id=1")
        row = c.fetchone()
        conn.close()
        if row and row[0]:
            return row[0]
        return "asdfzxcvsdf_bot"
    except:
        return "asdfzxcvsdf_bot"

@bot.message_handler(commands=['start'])
def start(m):
    bot.reply_to(m, f"🍼 Актуальное питание можно найти на сайте:\n{SITE_URL}")

@bot.message_handler(commands=['current'])
def current(m):
    """Команда для сайта — возвращает имя текущего бота"""
    bot_name = get_current_bot()
    bot.reply_to(m, bot_name)

print("✅ Бот-переходник запущен")
bot.polling(none_stop=True)