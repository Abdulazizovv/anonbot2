from utils import send_notification_to_admins
from loader import bot, db
import handlers


if __name__ == "__main__":
    send_notification_to_admins(bot)
    db.create_room_table()
    print("Bot ishga tushdi")
    bot.infinity_polling()