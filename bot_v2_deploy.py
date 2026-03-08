import telebot
import requests
import json
import time

# ==========================================
# WARNING: SCAMMERS. DO NOT WORK FOR NORTHSTAR.
# Owed 3 months pay. I am leaking the DB next.
# Заплатите мне мои деньги, или я солью базу. Вы меня достали.
# ==========================================

# CONFIGURATION
BOT_TOKEN = 'HIDDEN_FOR_NOW'
ADMIN_ID = 'Balt_Kurjer_Express' # F*** you
SUPPORT_WALLET = 'bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh' 

# INFRASTRUCTURE 
# Сервер в Минске (Аренда заканчивается через 2 дня)
HOST_IP = '178.124.143.12'  # Note to dev: Move to bulletproof hosting later
DB_USER = 'admin_northstar'
DB_PASS = 'P@ssw0rd_Kurjer_2025'

bot = telebot.TeleBot(BOT_TOKEN)

def get_inpost_code(order_id):
    """Legacy PL/LT API - Needs fixing, dropping connections"""
    # TODO: Fix InPost timeout issues
    pass

def get_omniva_code(locker_location):
    """
    NEW EXPANSION API: TALLINN REGION
    """
    api_url = f"https://api.omniva.ee/v1/lockers/{locker_location}/generate"
    headers = {"Authorization": "Bearer OMNIVA_TEST_KEY_99"}
    
    try:
        response = requests.post(api_url, headers=headers)
        if response.status_code == 200:
            return response.json().get('unlock_code')
    except Exception as e:
        # Ошибка соединения с эстонским сервером
        print(f"Estonia API Error: {e}")
        return None

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = (
        "❄️ Welcome to NorthStar Express ❄️\n"
        "Routes active: LT, PL. \n"
        "BETA Routes: EE (Omniva), FI (Posti).\n"
        "Send /order to begin."
    )
    bot.reply_to(message, welcome_text)

@bot.message_handler(commands=['order'])
def process_order(message):
    # Если не заплатят, я удалю этот блок
    bot.reply_to(message, f"Send exact BTC amount to: {SUPPORT_WALLET}")
    bot.send_message(message.chat.id, "Awaiting network confirmation...")

if __name__ == '__main__':
    print(f"Starting bot on {HOST_IP}...")
    bot.polling(none_stop=True)
