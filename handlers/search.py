from telebot import types
from loader import bot, db


@bot.message_handler(func=lambda message: message.text == "Tasodify suhbatdosh🔎")
def search_handler(message: types.Message):
    try:
        db.add_user_to_queue(message.from_user.id)

        bot.send_message(
            message.from_user.id,
            "Suhbatdosh qidirilmoqda...🔎"
        )

        suhbatdosh = db.get_random_user_from_queue(message.from_user.id)
        
        if not suhbatdosh:
            bot.send_message(
                message.from_user.id,
                "Kutib turing suhbatdosh yo'q ekan topilishi bilan chat boshlanadi"
            )
            return
        
        suhbatdosh_id = suhbatdosh[1]

        db.add_users_to_room(
            user1=message.from_user.id,
            user2=suhbatdosh_id
        )

        bot.send_message(
            message.from_user.id,
            "Suhbatdosh topildi!✅ "\
            "Suhbatni boshlang."\
            "Chiqish uchun /exit"
        )

        bot.send_message(
            suhbatdosh_id,
            "Suhbatdosh topildi!✅ "\
            "Suhbatni boshlang."\
            "Chiqish uchun /exit"
        )
    except Exception as err:
        print(err)

        bot.send_message(
            message.from_user.id,
            "Nimadir xatolik ketdi"
        )
        