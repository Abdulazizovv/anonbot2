from telebot.types import ReplyKeyboardMarkup, KeyboardButton


main_menu = ReplyKeyboardMarkup(resize_keyboard=True)
btn1 = KeyboardButton(text="Tasodify suhbatdosh🔎")
main_menu.add(btn1)