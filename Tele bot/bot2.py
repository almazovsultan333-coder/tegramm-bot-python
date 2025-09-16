# import telebot

# TOKEN = '8283304389:AAFBwfGOK3spnX7mTkyK3g-tQb_wRX6kIEg'
# bot = telebot.TeleBot(TOKEN)


# @bot.message_handler(commands=['start'])
# def send_welcome(message):
#     keyboard = telebot.types.ReplyKeyboardMarkup(row_width=1,resize_keyboard=True)
#     button1 = telebot.types.KeyboardButton('gucci')
#     button2 = telebot.types.KeyboardButton('perfume')
#     button3 = telebot. types. KeyboardButton('Video-Nike')
#     button4 = telebot.types.KeyboardButton('Help')
#     button5 = telebot.types.KeyboardButton('Audio')
#     keyboard.add=(button1, button2, button3, button4, button5)


# bot.send_message(message.chat.id, "Welcome to my shopping bot!", reply_markup=keyboard)

# @bot.message_handler(func=lambda message: message.text == 'gucci')
# def send_nike(message):
#     with open 



import telebot

TOKEN = "8283304389:AAFBwfGOK3spnX7mTkyK3g-tQb_wRX6kIEg"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    keyboard = telebot.types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True)
    button1 = telebot.types.KeyboardButton('gucci')
    button2 = telebot.types.KeyboardButton('perfume')
    button3 = telebot.types.KeyboardButton('Video-Nike')
    button4 = telebot.types.KeyboardButton('Help')
    button5 = telebot.types.KeyboardButton('Audio')
    keyboard.add(button1, button2, button3, button4, button5)

    bot.send_message(message.chat.id, "Welcome to my shopping bot! Please choose an option:", reply_markup=keyboard)


@bot.message_handler(func=lambda message: message.text == 'gucci')
def send_nike(message):
    
    with open('Dizajn-bez-nazvaniya-22.png', 'rb') as img:
        bot.send_photo(message.chat.id, img, caption="This is the first shirt. Nice!")

@bot.message_handler(func=lambda message: message.text == 'perfume')
def send_nike(message):

    with open('6758293697.jpg', 'rb') as img:
        bot.send_photo(message.chat.id, img, caption="бул жакшы духи окшойт!")


@bot.message_handler(func=lambda message: message.text == 'Video-Nike')
def send_video_nike(message):
    
    with open('video.htm', 'rb') as vid:
        bot.send_video(message.chat.id, vid, caption="Это видео.")


@bot.message_handler(func=lambda message: message.text == 'Help')
def send_help(message):
    
    bot.send_message(message.chat.id, "Это справочное сообщение. Введите /start для начала работы с ботом.")


@bot.message_handler(func=lambda message: message.text == 'Audio')
def send_audio(message):
    
    with open('', 'rb') as audio:
        bot.send_voice(message.chat.id, audio, caption="Это аудиосообщение.")


bot.polling()