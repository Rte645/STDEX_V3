import telebot
from telebot import types

bot = telebot.TeleBot("8199972459:AAFUQponGi2b4gPgSlWmPIUaDtOtWD2dDz4")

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
def welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("Main Menu"))
    bot.send_message(message.chat.id, "Welcome!\nClick 'Main Menu' to open features.", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "Main Menu")
def main_menu(message):
    bot.send_message(message.chat.id, "🔹 Main Menu:\nSelect a feature:", reply_markup=get_main_menu())

# Main menu feature placeholder
@bot.callback_query_handler(func=lambda call: call.data in ["sniper","buy","whale","help","settings"])
def feature_placeholder(call):
    back = types.InlineKeyboardMarkup()
    back.add(types.InlineKeyboardButton("🔙 Back", callback_data="return_main"))
    bot.edit_message_text("Feature coming soon!", call.message.chat.id, call.message.message_id, reply_markup=back)

@bot.callback_query_handler(func=lambda call: call.data in ["return_main"])
def go_mainmenu(call):
    bot.edit_message_text("🔹 Main Menu:\nSelect a feature:", call.message.chat.id, call.message.message_id, reply_markup=get_main_menu())

# Wallet chain select menu (as before)
chains = [
    ("BSC", "chain_BSC"),
    ("ETH", "chain_ETH"),
    ("BASE", "chain_BASE"),
    ("SOL", "chain_SOL"),
    ("ARB", "chain_ARB"),
    ("TRX", "chain_TRX"),
    ("TON", "chain_TON"),
]
@bot.callback_query_handler(func=lambda call: call.data == "wallet")
def wallet_chain_menu(call):
    inline = types.InlineKeyboardMarkup(row_width=3)
    for i in range(0, len(chains), 3):
        row = [types.InlineKeyboardButton(name, callback_data=cb) for name, cb in chains[i:i + 3]]
        inline.row(*row)
    inline.add(types.InlineKeyboardButton("Return", callback_data="return_main"))
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text="Select the target chain. You can remove or add missing chains through /chains.",
        reply_markup=inline,
    )

# --- Wallet Action Menu after chain click (EXACT SS DESIGN) ---
@bot.callback_query_handler(func=lambda call: call.data.startswith("chain_"))
def wallet_action_menu(call):
    inline = types.InlineKeyboardMarkup(row_width=2)
    inline.add(
        types.InlineKeyboardButton("ℹ️ Help", callback_data="wallet_help"),
        types.InlineKeyboardButton("Return", callback_data="wallet_chain_return"),
    )
    inline.add(types.InlineKeyboardButton("🗂️ Rearrange Wallets", callback_data="wallet_rearrange"))
    inline.add(
        types.InlineKeyboardButton("Import Wallet", callback_data="wallet_import"),
        types.InlineKeyboardButton("Generate Wallet", callback_data="wallet_generate"),
    )
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text="ℹ️ Wallet not found. Please import or generate.",
        reply_markup=inline,
    )

# Wallet Action button handlers
@bot.callback_query_handler(func=lambda call: call.data in ["wallet_help","wallet_rearrange","wallet_import","wallet_generate"])
def wallet_actions(call):
    back = types.InlineKeyboardMarkup()
    back.add(types.InlineKeyboardButton("Return", callback_data="wallet_chain_return"))
    if call.data == "wallet_help":
        msg = "Help: Wallet setup & security guide."
    elif call.data == "wallet_rearrange":
        msg = "You can rearrange your wallets here."
    elif call.data == "wallet_import":
        msg = "Send your private key to import the wallet."
    elif call.data == "wallet_generate":
        msg = "Generating a new wallet..."
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text=msg,
        reply_markup=back
    )

@bot.callback_query_handler(func=lambda call: call.data=="wallet_chain_return")
def wallet_chain_return(call):
    wallet_chain_menu(call)

if __name__ == "__main__":
    bot.polling()
