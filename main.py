import telebot
from telebot import TeleBot
import random, time
from flask_sqlalchemy import SQLAlchemy
from flask import Flask
from datetime import datetime, timedelta
import requests
from bs4 import BeautifulSoup
from config import token

bot = telebot.TeleBot(token)
print(token)


app = Flask(__name__)
#Задаем секретный ключ для работы session
app.secret_key = 'my_top_secret_34523'
#Подключение SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
#Создание db
db = SQLAlchemy(app)

class GlobalWarmingQuestion(db.Model):
    user_id = db.Column(db.Integer, primary_key=True)
    user_name = db.Column(db.String(100), nullable = False)


with app.app_context():
    print('Resetting database...')
    db.drop_all()         # Deletes all tables
    db.create_all()       # Recreates tables based on models
    print('Database reset complete.')

with app.app_context():
    print('start')
    db.create_all()
    print('finish')


class Car:
    def __init__(self):
        self.brand = None
        self.color = None
        self.power = None

car_users = {}
car_users_prog = {}

name = ''
ara = 0

@bot.message_handler(commands=['start'])
def func(message):
    global ara
    bot.reply_to(message, f'hello my fellow friend {message.from_user.first_name} how would you like me to call ya?')
    ara = 1
 

@bot.message_handler(commands = ['name'])
def name(message):
    global name
    bot.send_message(message.chat.id, f'your name is: {name}')



       
@bot.message_handler(commands=['add_car'])
def add_car(message):
    global car_users, car_users_prog
    user_id = message.from_user.id
    car_users[user_id] = Car()
    car_users_prog[user_id] = 1
    bot.send_message(message.chat.id, 'what brand would you like your card be?')
    

#@bot.message_handler(commands=['info'])


@bot.message_handler(commands = ['car_info'])
def car_info(message):
    global car_users, car_users_prog
    user_id = message.from_user.id
    car_user = car_users.get(user_id)
    if car_user:
        bot.send_message(message.chat.id, f'the brand of your car is: {car_user.brand}\nthe color of your car is: {car_user.color}\nthe speed of your car is: {car_user.power}\n meh car 0/10')
    else: 
        bot.send_message(message.chat.id, 'go create a car first use /add_car')



@bot.message_handler(content_types=['text'])
def name_getter(message):
    global ara, car_users, car_users_prog, name
    text_1 = message.text
    user_id = message.from_user.id

    if ara:
        name = text_1
        bot.send_message(message.chat.id, f'hello and welcome to the wonderland my dear friend {name}')
        ara = 0
#    else:
 #       bot.send_message(message.chat.id, text_1)


    if user_id in car_users_prog:
        step = car_users_prog[user_id]
        car_user = car_users[user_id]
        if step == 1:
            car_user.brand = text_1
            bot.reply_to(message, f"you've selected: {text_1}\nnow select the color")
            car_users_prog[user_id] = 2
        if step == 2:
            car_user.color = text_1
            bot.reply_to(message, f'the color of your car is: {text_1}. now choose the max speed in kph')
            car_users_prog[user_id] = 3
        if step == 3:
            car_user.power = text_1
            bot.reply_to(message, f'you chose: {text_1}kmp nice your car is done')
            del car_users_prog[user_id]

        




bot.delete_my_commands(scope=None, language_code=None)

bot.set_my_commands(
    commands= [
        telebot.types.BotCommand("/start","register"),
        telebot.types.BotCommand("/name", "ill say your name"),
        telebot.types.BotCommand("/car_info","to know your stats"),
        telebot.types.BotCommand("/add_car","daily quiz")
        
            ],
    # scope=telebot.types.BotCommandScopeChat(12345678)  # use for personal command for users
    # scope=telebot.types.BotCommandScopeAllPrivateChats()  # use for all private chats
)

# check command
cmd = bot.get_my_commands(scope=None, language_code=None)
print([c.to_json() for c in cmd])
        

print('!')
bot.polling()









