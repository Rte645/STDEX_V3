import telebot
from telebot import types

bot = telebot.TeleBot("8199972459:AAFUQponGi2b4gPgSlWmPIUaDtOtWD2dDz4")

@bot.message_handler(commands=['start', 'menu'])
def welcome_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    # Main Menu buttons
    btn1 = types.KeyboardButton("🟢 Sniper Bot")
    btn2 = types.KeyboardButton("💼 Wallet Bot")
    btn3 = types.KeyboardButton("🐋 Whale Bot")
    btn4 = types.KeyboardButton("🛒 Buy Bot")
    btn5 = types.KeyboardButton("❓ Help/Support")
    btn6 = types.KeyboardButton("⚙️ Settings")
    markup.add(btn1, btn2)
    markup.add(btn3, btn4)
    markup.add(btn5, btn6)
    bot.send_message(message.chat.id, "🔹 Welcome to Maestro-like DeFi Bot!\nSelect a feature:", reply_markup=markup)

@bot.message_handler(func=lambda m: True)
def main_menu(message):
    if message.text == "🟢 Sniper Bot":
        bot.reply_to(message, "Sniper Bot features coming soon!")
    elif message.text == "💼 Wallet Bot":
        bot.reply_to(message, "Wallet Bot features coming soon!")
    elif message.text == "🐋 Whale Bot":
        bot.reply_to(message, "Whale Bot features coming soon!")
    elif message.text == "🛒 Buy Bot":
        bot.reply_to(message, "Buy Bot features coming soon!")
    elif message.text == "❓ Help/Support":
        bot.reply_to(message, "Contact support: @Mamunhaque")
    elif message.text == "⚙️Settings":
        bot.reply_to(message, "Buy Bot features coming soon!")
    else:
        bot.reply_to(message, "Use /menu to start!")

if __name__ == "__main__":
    bot.polling()
