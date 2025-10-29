# wallet.py
from eth_account import Account
from mnemonic import Mnemonic

def validate_wallet_input(input_text):
    input_text = input_text.strip()
    # Private key support: "0x..." OR just 64 char hex string
    key = None
    if input_text.startswith("0x") and len(input_text) == 66:
        key = input_text
    elif len(input_text) == 64 and all(c in "0123456789abcdefABCDEF" for c in input_text):
        key = "0x" + input_text
    if key:
        try:
            acct = Account.from_key(key)
            return acct.address
        except Exception as e:
            return None
    # ... mnemonic handling same as previous
    return None
# wallet.py EXTRA
from mnemonic import Mnemonic
from eth_account import Account

def generate_new_wallet():
    mnemo = Mnemonic("english")
    phrase = mnemo.generate(strength=128)  # 12-word mnemonic
    acct = Account.from_mnemonic(phrase)
    return {
        "mnemonic": phrase,
        "address": acct.address
    }
# wallet.py

user_wallets = {}  # user_id: {"chain": [addresses]}

def add_wallet(user_id, chain, address):
    user_wallets.setdefault(user_id, {})
    user_wallets[user_id].setdefault(chain, [])
    user_wallets[user_id][chain].append(address)

def list_wallets(user_id, chain=None):
    # chain==None হলে সব দেখাবে, chain দিলে ফিল্টার করে
    uws = user_wallets.get(user_id, {})
    if chain:
        return uws.get(chain, [])
    return uws

# আগের mnemonic/import/address validate functionগুলোও এখানে রাখুন
# wallet.py

def buy_token(chain, address, token):
    return f"Demo: Buying {token} on {chain} with wallet {address}"

def swap_token(chain, address, from_token, to_token):
    return f"Demo: Swapping {from_token} to {to_token} on {chain} using {address}"

def sniper_token(chain, address, token):
    return f"Demo: Sniper bot activated for {token} on {chain} with wallet {address}"

