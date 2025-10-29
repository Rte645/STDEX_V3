# menu.py
from telebot import types
from config import CHAIN_LIST

def get_main_menu():
    inline = types.InlineKeyboardMarkup()
    inline.row(
        types.InlineKeyboardButton("🟢 Sniper Bot", callback_data="sniper"),
        types.InlineKeyboardButton("💼 Wallet Bot", callback_data="wallet")
    )
    inline.row(
        types.InlineKeyboardButton("🐋 Whale Bot", callback_data="whale"),
        types.InlineKeyboardButton("🛒 Buy Bot", callback_data="buy")
    )
    inline.row(
        types.InlineKeyboardButton("❓ Help/Support", callback_data="help"),
        types.InlineKeyboardButton("⚙️Settings", callback_data="settings")
    )
    return inline

def get_chain_menu():
    inline = types.InlineKeyboardMarkup(row_width=3)
    for i in range(0, len(CHAIN_LIST), 3):
        row = [types.InlineKeyboardButton(name, callback_data=cb) for name, cb in CHAIN_LIST[i:i+3]]
        inline.row(*row)
    inline.add(types.InlineKeyboardButton("Return", callback_data="return_main"))
    return inline

def get_wallet_action_menu():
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
    return inline
