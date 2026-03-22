import telebot
from telebot import types

TOKEN = "8630881123:AAFjomtKs2qmitm15L_GAX9vJBWEaUJS8xU"
bot = telebot.TeleBot(TOKEN)


def main_keyboard():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add("Расписание уроков")
    keyboard.add("Расписание звонков")
    keyboard.add("Домашнее задание")
    keyboard.add("Новости")
    return keyboard


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Выберите кнопку",
        reply_markup=main_keyboard()
    )


@bot.message_handler(func=lambda message: True)
def handle_buttons(message):
    if message.text == "Расписание звонков":
        bot.send_message(message.chat.id,
            "Понедельник - пятница:\n"
            "1. 8.30-9.15\n"
            "2. 9.20-10.05\n"
            "3. 10.25-11.10\n"
            "4. 11.30-12.15\n"
            "5. 12.30-13.15\n"
            "6. 13.30-14.15\n"
            "7. 14.30-15.10\n"
            "8. 15.25-16.05\n"
            "9. 16.10-16.50\n"
            "10. 16.55-17.35\n\n"
            "Суббота:\n"
            "1. 8.30-9.10\n"
            "2. 9.15-9.55\n"
            "3. 10.05-10.45\n"
            "4. 11.00-11.40\n"
            "5. 11.45-12.25\n"
            "6. 12.30-13.10\n"
            "7. 13.20-14.00\n"
            "8. 14.10-14.50\n"
            "9. 14.55-15.35\n"
            "10. 15.40-16.20"
        )

    elif message.text == "Расписание уроков":
        bot.send_message(message.chat.id,
            "Понедельник:\n"
            "1. Классный час\n"
            "2. Родной (русский) язык / Родной (татарский) язык\n"
            "3. Физическая культура\n"
            "4. История\n"
            "5. География\n"
            "6. Алгебра\n"
            "7. Информатика\n\n"
            "Вторник:\n"
            "1. Геометрия\n"
            "2. История\n"
            "3. Физика\n"
            "4. Иностранный (английский) язык\n"
            "5. Русский язык\n"
            "6. Вероятность и статистика\n"
            "7. Биология\n\n"
            "Среда:\n"
            "1. Русский язык\n"
            "2. Литература\n"
            "3. Алгебра\n"
            "4. Иностранный (английский) язык\n"
            "5. Физическая культура\n"
            "6. Алгебра\n"
            "7. Труд\n\n"
            "Четверг:\n"
            "1. Иностранный язык\n"
            "2. Геометрия\n"
            "3. Физика\n"
            "4. Информатика\n"
            "5. Русский язык\n"
            "6. Литература\n\n"
            "Пятница:\n"
            "1. География\n"
            "2. Родная (русская) литература / Родная (татарская) литература\n"
            "3. Русский язык\n"
            "4. Физика\n"
            "5. Алгебра\n"
            "6. История"
        )

    elif message.text == "Домашнее задание":
        bot.send_message(message.chat.id,
            "Понедельник:\n"
            "1. Алгебра — доделать свой вариант КР\n\n"
            "Вторник:\n"
            "1. Иностранный (английский) язык — стр.32-33 выполнить\n"
            "2. Биология — §19 учить\n\n"
            "Среда:\n"
            "1. Прочитать «Юшку»"
        )

    elif message.text == "Новости":
        bot.send_message(message.chat.id, "Новостей пока нет")

    else:
        bot.send_message(message.chat.id, "Выберите кнопку")


bot.polling()
