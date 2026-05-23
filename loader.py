from telebot import TeleBot
from config import TOKEN
from db import Database


db = Database()

bot = TeleBot(token=TOKEN, parse_mode="HTML")