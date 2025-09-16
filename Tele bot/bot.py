# import telebot
# from time import sleep

# TOKEN = '8066170218:AAH8KZbguNR5QqfU5FCSQIWQiPODO3Tmvtc'

# bot = telebot.TeleBot(TOKEN)

# @bot.message_handler(comands=['start'])
# def start(message):
#     bot.send_message(message.chat.id, "Привет, я бот. Чем могу помочь?")

# @bot.message_handler(content_types=['text'])
# def text(message):
#     if message.text == "Привет" or message.text == "привет":
#         bot.send_message(message.from_user.id, "Привет как ты")

#     elif message.text == "все хорошо":
#      sleep(5)
#     bot.send_message(message.from_user 10, "Пойдет сам как чувак")
#     elif message.text == "какие новости"
#     sleep(2)
# bot.send_message(message.from_user.id, "пока ничего")

# bot.infinity_polling()





# import logging
# from aiogram import Bot, Dispatcher,types
# from aiogram.filters import Command
# from aiogram.types import Message
# import asyncio


# API_TOKEN = "8019629670:AAFtSdUE2GRkUgizukHffPEPdJn6Wy4bgQc"

# logging.basicConfig(level=logging.INFO)

# bot = Bot("8019629670:AAFtSdUE2GRkUgizukHffPEPdJn6Wy4bgQc")
# dp = Dispatcher()


# tasks = {}


# @dp.message(Command("start"))
# async def cmd_start(message: Message):
#     await message.answer("Привет! Я  бот \n"
#                          "Команды:\n"
#                          "/add <текст> — добавить задачу\n"
#                          "/list —  список\n"
#                          "/done <номер> — отметить ")


# @dp.message(Command("add"))
# async def cmd_add(message: Message):
#     user_id = message.from_user.id
#     text = message.text.replace("/add", "").strip()

#     if not text:
#         await message.answer("Напиши задачу после команды. Например:\n"
#                              "/add Выучить Python")
#         return

#     if user_id not in tasks:
#         tasks[user_id] = []

#     tasks[user_id].append([text, False])  
#     await message.answer(f" Задача добавлена: {text}")


# @dp.message(Command("list"))
# async def cmd_list(message: Message):
#     user_id = message.from_user.id
#     if user_id not in tasks or len(tasks[user_id]) == 0:
#         await message.answer("У тебя пока нет задач ")
#         return

#     text = " Твои задачи:\n\n"
#     for i, (task, done) in enumerate(tasks[user_id], start=1):
#         status = "✅" if done else "❌"
#         text += f"{i}. {task} [{status}]\n"

#     await message.answer(text)


# @dp.message(Command("done"))
# async def cmd_done(message: Message):
#     user_id = message.from_user.id
#     if user_id not in tasks or len(tasks[user_id]) == 0:
#         await message.answer("Нет задач для выполнения.")
#         return

#     try:
#         num = int(message.text.replace("/done", "").strip())
#     except ValueError:
#         await message.answer("Напиши номер задачи. Например:\n/done 2")
#         return

#     if 1 <= num <= len(tasks[user_id]):
#         tasks[user_id][num-1][1] = True
#         await message.answer(f" Задача №{num} выполнена!")
#     else:
#         await message.answer("Нет такой задачи.")


# async def main():
#     await dp.start_polling(bot)

# if __name__ == "__main__":
#     asyncio.run(main())



