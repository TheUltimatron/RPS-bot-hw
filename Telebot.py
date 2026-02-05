import telebot
import random
from telebot import types

TOKEN = '7782941307:AAH55TPCMmYRx9M1KtEYO1hTVUs8qTxH9yU'
bot = telebot.TeleBot(TOKEN)

options = ["Камень", "Ножницы", "Бумага"]

# Словарь для хранения счёта: {user_id: {'user': 0, 'bot': 0}}
stats = {}

@bot.message_handler(commands=['start', 'game'])
def start_game(message):
    user_id = message.from_user.id
    # Если пользователя нет в базе, создаем ему нулевой счёт
    if user_id not in stats:
        stats[user_id] = {'user': 0, 'bot': 0}
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("Камень", "Ножницы", "Бумага")
    
    bot.send_message(message.chat.id, "Выбирай снаряд!", reply_markup=markup)

@bot.message_handler(func=lambda message: message.text in options)
def play(message):
    user_id = message.from_user.id
    
    # Проверка на случай, если нажали кнопку без команды /start
    if user_id not in stats:
        stats[user_id] = {'user': 0, 'bot': 0}

    user_choice = message.text
    bot_choice = random.choice(options)
    
    if user_choice == bot_choice:
        result = "Ничья!"
    elif (user_choice == "Камень" and bot_choice == "Ножницы") or \
         (user_choice == "Ножницы" and bot_choice == "Бумага") or \
         (user_choice == "Бумага" and bot_choice == "Камень"):
        result = "Чтож, твоя победа!"
        stats[user_id]['user'] += 1
    else:
        result = "ХАХА ЛОХ Я ПОБЕДИЛ"
        stats[user_id]['bot'] += 1
    
    # Формируем сообщение со счётом
    score_text = f"Вы: {stats[user_id]['user']} | Бот: {stats[user_id]['bot']}"
    
    bot.reply_to(message, f"Мой выбор: {bot_choice}\n{result}\n\n🏆 Счёт игры:\n{score_text}")

bot.polling()