from telebot import TeleBot
from config import ADMINS
from time import sleep


def send_notification_to_admins(bot: TeleBot):
    if not ADMINS:
        return
    
    for admin in ADMINS:
        bot.send_message(
            admin,
            "Bot ishga tushdi"
        )
        sleep(0.3)
    return