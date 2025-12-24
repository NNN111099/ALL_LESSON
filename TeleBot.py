# import telebot
# from dotenv import load_dotenv
# import os

# load_dotenv()
# TOKEN = os.getenv("token")
# bot = telebot.TeleBot(TOKEN)

# @bot.massage_handler(commands=["start"])
# def start(message):
#     first = message.from_user.first_name or "Friend"
#     bot.send_message(message.chat.id, f"Hi, {first}! I your helper bot.")



# @bot.message_handler(commands=["help"])
# def help(message):
#     bot.send_message(message.chat.id, "Available commands:"\
#                                       "\n/start - start chat"\
#                                       "\n/help - get help"\
#                                       "Write any text, I'll answer quickly")
# @bot.message_handler(func=lambda message: True)

# def echo(message):
#     bot.send_message(message.chat.id,f"You wrote: {message.text}")

# print("The bot is launched")
# bot.polling(none_stop=True)


