# bot.py
import telebot
from config import BOT_TOKEN
from menu import get_main_menu, get_chain_menu, get_wallet_action_menu
from wallet import validate_wallet_input

bot = telebot.TeleBot(BOT_TOKEN)
import_state = {}

@bot.message_handler(commands=['start'])
def welcome(message):
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(telebot.types.KeyboardButton("Main Menu"))
    bot.send_message(message.chat.id, "Welcome!\nClick 'Main Menu' to open features.", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text == "Main Menu")
def main_menu(message):
    bot.send_message(message.chat.id, "🔹 Main Menu:\nSelect a feature:", reply_markup=get_main_menu())

@bot.callback_query_handler(func=lambda call: call.data == "wallet")
def wallet_chain_menu(call):
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text="Select the target chain. You can remove or add missing chains through /chains.",
        reply_markup=get_chain_menu(),
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith("chain_"))
def wallet_actions_menu(call):
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text="ℹ️ Wallet not found. Please import or generate.",
        reply_markup=get_wallet_action_menu(),
    )

@bot.callback_query_handler(func=lambda call: call.data == "wallet_import")
def import_wallet_askkey(call):
    user = call.from_user.id
    import_state[user] = 'waiting_import'
    back = telebot.types.InlineKeyboardMarkup()
    back.add(telebot.types.InlineKeyboardButton("Return", callback_data="wallet_chain_return"))
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text="Send your Private Key or Mnemonic phrase to import wallet.\n⚠️ Never share it elsewhere.",
        reply_markup=back,
    )

@bot.message_handler(func=lambda m: import_state.get(m.from_user.id) == 'waiting_import')
def import_wallet_submit(message):
    user = message.from_user.id
    w_addr = validate_wallet_input(message.text)
    import_state.pop(user, None)
    if w_addr:
        bot.reply_to(message, f"✅ Successfully imported!\nWallet address: `{w_addr}`", parse_mode="Markdown")
    else:
        bot.reply_to(message, "❌ Invalid private key or mnemonic phrase.\nPlease try 'Import Wallet' again.")

@bot.callback_query_handler(func=lambda call: call.data == "wallet_chain_return")
def wallet_chain_return(call):
    wallet_chain_menu(call)

if __name__ == "__main__":
    bot.polling()
@bot.callback_query_handler(func=lambda call: call.data == "wallet_generate")
def wallet_generate(call):
    wallet = generate_new_wallet()
    back = telebot.types.InlineKeyboardMarkup()
    back.add(telebot.types.InlineKeyboardButton("Return", callback_data="wallet_chain_return"))
    msg = (
        "🔒 *Your Wallet Generated!* \n"
        "Mnemonic phrase (Save securely!):\n`{}`\nWallet address:\n`{}`"
    ).format(wallet["mnemonic"], wallet["address"])
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text=msg,
        parse_mode="Markdown",
        reply_markup=back
    )
    # এখানে session dict/database/code structure-এ অ্যাড্রেস যুক্ত করতে পারবেন
