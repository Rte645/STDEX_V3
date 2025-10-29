import telebot
from telebot import types

bot = telebot.TeleBot("8199972459:AAFUQponGi2b4gPgSlWmPIUaDtOtWD2dDz4")

# Main menu features as InlineKeyboardButton
def get_main_menu():
    inline = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton("🟢 Sniper Bot", callback_data="sniper")
    btn2 = types.InlineKeyboardButton("💼 Wallet Bot", callback_data="wallet")
    btn3 = types.InlineKeyboardButton("🐋 Whale Bot", callback_data="whale")
    btn4 = types.InlineKeyboardButton("🛒 Buy Bot", callback_data="buy")
    btn5 = types.InlineKeyboardButton("❓ Help/Support", callback_data="help")
    btn6 = types.InlineKeyboardButton("⚙️Settings", callback_data="settings")
    inline.row(btn1, btn2)
    inline.row(btn3, btn4)
    inline.row(btn5, btn6)
    return inline

@bot.message_handler(commands=['start'])
def show_mainmenu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("Main Menu"))
    bot.send_message(message.chat.id, "Welcome!\nClick 'Main Menu' to open features.", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "Main Menu")
def feature_btns(message):
    bot.send_message(message.chat.id, "🔹 Main Menu:\nSelect a feature:", reply_markup=get_main_menu())

# Callback for main menu features
@bot.callback_query_handler(func=lambda call: call.data!="wallet")
def feature_callback(call):
    # Example: Each button handler goes here (Edit message, show info, Back to Main)
    back = types.InlineKeyboardMarkup()
    back.add(types.InlineKeyboardButton("🔙 Back", callback_data="return_main"))
    bot.edit_message_text(f"{call.data.capitalize()} feature coming soon!", call.message.chat.id, call.message.message_id, reply_markup=back)

@bot.callback_query_handler(func=lambda call: call.data == "return_main")
def return_to_main(call):
    bot.edit_message_text("🔹 Main Menu:\nSelect a feature:", call.message.chat.id, call.message.message_id, reply_markup=get_main_menu())

# Wallet Bot special callback—chain selection (design like image)
@bot.callback_query_handler(func=lambda call: call.data == "wallet")
def wallet_chain_menu(call):
    inline = types.InlineKeyboardMarkup(row_width=3)
    inline.add(types.InlineKeyboardButton("Return", callback_data="return_main"))
    inline.add(
        types.InlineKeyboardButton("SOL", callback_data="chain_SOL"),
        types.InlineKeyboardButton("BSC", callback_data="chain_BSC"),
        types.InlineKeyboardButton("BASE", callback_data="chain_BASE"),
    )
    inline.add(
        types.InlineKeyboardButton("ETH", callback_data="chain_ETH"),
        types.InlineKeyboardButton("SONIC", callback_data="chain_SONIC"),
        types.InlineKeyboardButton("AVAX", callback_data="chain_AVAX"),
    )
    inline.add(
        types.InlineKeyboardButton("ARB", callback_data="chain_ARB"),
        types.InlineKeyboardButton("HYPE", callback_data="chain_HYPE"),
        types.InlineKeyboardButton("PLASMA", callback_data="chain_PLASMA"),
    )
    inline.add(
        types.InlineKeyboardButton("TRX", callback_data="chain_TRX"),
        types.InlineKeyboardButton("TON", callback_data="chain_TON"),
    )
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text="Select the target chain. You can remove or add missing chains through /chains.",
        reply_markup=inline
    )

# Optional: Each chain selection handler
@bot.callback_query_handler(func=lambda call: call.data.startswith("chain_"))
def chain_select(call):
    chain = call.data.split('_')[1]
    back = types.InlineKeyboardMarkup()
    back.add(types.InlineKeyboardButton("Return", callback_data="wallet"))
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text=f"You selected {chain}. (Next action here!)",
        reply_markup=back
    )
    

if __name__ == "__main__":
    bot.polling()
