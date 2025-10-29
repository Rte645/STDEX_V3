import telebot
from telebot import types

bot = telebot.TeleBot("8199972459:AAFUQponGi2b4gPgSlWmPIUaDtOtWD2dDz4")
chain_choices = ["ETH", "BSC", "BASE", "LINEA", "ARB"]

@bot.message_handler(commands=['start', 'menu'])
def welcome_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("🟢 Sniper Bot")
    btn2 = types.KeyboardButton("💼 Wallet Bot")
    btn3 = types.KeyboardButton("🐋 Whale Bot")
    btn4 = types.KeyboardButton("🛒 Buy Bot")
    btn5 = types.KeyboardButton("❓ Help/Support")
    btn6 = types.KeyboardButton("⚙️Settings")
    markup.add(btn1, btn2)
    markup.add(btn3, btn4)
    markup.add(btn5, btn6)
    bot.send_message(message.chat.id, "🔹 Welcome to Maestro-like DeFi Bot!\nSelect a feature:", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "⚙️Settings")
def settings_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("➕ Add Wallet")
    btn2 = types.KeyboardButton("➖ Remove Wallet")
    btn3 = types.KeyboardButton("🌐 Change Language")
    btn4 = types.KeyboardButton("🔔 Toggle Notifications")
    btn5 = types.KeyboardButton("🔙 Back to Main Menu")
    markup.add(btn1, btn2)
    markup.add(btn3)
    markup.add(btn4, btn5)
    bot.send_message(message.chat.id, "⚙️ Settings:\nChoose option:", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "➕ Add Wallet")
def add_wallet(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for chain in chain_choices:
        markup.add(types.KeyboardButton(chain))
    markup.add(types.KeyboardButton("🔙 Back"))
    bot.send_message(message.chat.id, "Select chain for your wallet:", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text in chain_choices)
def choose_chain(message):
    chain = message.text
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("Import Wallet")
    btn2 = types.KeyboardButton("Generate Wallet")
    btn3 = types.KeyboardButton("🔙 Back")
    markup.add(btn1, btn2)
    markup.add(btn3)
    bot.send_message(message.chat.id, f"You selected {chain}.\nChoose wallet action:", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "Import Wallet")
def import_wallet(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("🔙 Back"))
    bot.send_message(message.chat.id, "Send your private key (Never share with anyone else!)", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "Generate Wallet")
def generate_wallet(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("🔙 Back"))
    bot.send_message(message.chat.id, "Wallet generated! (Demo: function add করুন)", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "➖ Remove Wallet")
def remove_wallet(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("🔙 Back"))
    bot.send_message(message.chat.id, "Send wallet address to remove:", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "🌐 Change Language")
def change_language(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("🔙 Back"))
    bot.send_message(message.chat.id, "Select language:\n1. English\n2. বাংলা", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "🔔 Toggle Notifications")
def toggle_notifications(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("🔙 Back"))
    bot.send_message(message.chat.id, "Notifications toggled!", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "🔙 Back")
def go_back(message):
    # User last menu detect, here just go to Settings
    settings_menu(message)

@bot.message_handler(func=lambda m: m.text == "🔙 Back to Main Menu")
def back_main_menu(message):
    welcome_menu(message)

@bot.message_handler(func=lambda m: True)
def main_menu(message):
    if message.text == "🟢 Sniper Bot":
        bot.reply_to(message, "Sniper Bot features coming soon! Use 🔙 Back for menu.")
    elif message.text == "💼 Wallet Bot":
        bot.reply_to(message, "Wallet Bot features coming soon! Use 🔙 Back for menu.")
    elif message.text == "🐋 Whale Bot":
        bot.reply_to(message, "Whale Bot features coming soon! Use 🔙 Back for menu.")
    elif message.text == "🛒 Buy Bot":
        bot.reply_to(message, "Buy Bot features coming soon! Use 🔙 Back for menu.")
    elif message.text == "❓ Help/Support":
        bot.reply_to(message, "Contact support: @your_support\nUse 🔙 Back for menu.")
    else:
        bot.reply_to(message, "Use /menu to start or 🔙 Back for previous menu.")

if __name__ == "__main__":
    bot.polling()
