from loader import bot, db
from telebot import types
from keyboards import main_menu


@bot.message_handler(commands=["start"])
def start_handler(message: types.Message):
    
    bot.send_message(message.from_user.id, "Assalom alaykum, anonim suhbat botga xush kelibsiz!", reply_markup=main_menu)
    
    try:
        db.register_user(
            user_id=message.from_user.id,
            username=message.from_user.username,
            full_name=message.from_user.full_name
        )
    except Exception as err:
        print(err)