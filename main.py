import telebot
import sqlite3
import re

BOT_TOKEN = "8260202122:AAEHb8e9ZZvqOYnlMipriPs8xMCF10WHr_c"
PATTERN_NUM = r"(\+\d\(\d{3}\)-\d{3}-\d{2})"
PATTERN_DATE = r"(\d{2}\.\d{2}\.\d{4})"
PATTERN = fr"%save {PATTERN_DATE}, {PATTERN_NUM}"
GET_PATTERN = fr"%get {PATTERN_DATE}"


con = sqlite3.connect("database.db")
cur = con.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS users (date TEXT, number TEXT)")
con.commit()
con.close()

class Bot(telebot.TeleBot):
    def __init__(self):
        super().__init__(BOT_TOKEN)
        @self.message_handler(commands=["start"])
        def start(message):
            self.send_message(message.chat.id, "Здравствуйте, напишите свой номер телефона и дату рождения в формате:"
                                               "\n%save \"дд.мм.гггг\", +1(234)-567-89")

        @self.message_handler(commands=["help"])
        def help(message):
            self.send_message(message.chat.id, "Привет")

        @self.message_handler(commands=["info"])
        def info(message):
            self.send_message()
            con = sqlite3.connect("database.db")
            cur = con.cursor()
            cur.execute("")
            self.send_message()

        @self.message_handler(content_types=["text"])
        def text_handler(message):
            try:
                message_text = message.text
                if message_text.startswith("%save"):
                    match_message = re.match(PATTERN, message_text)
                    if not match_message:
                        self.send_message(message.chat.id, "Неверный формат сообщения :<")
                        return

                    user_date, user_number = match_message.groups()

                    con = sqlite3.connect("database.db")
                    cur = con.cursor()
                    cur.execute(f"INSERT INTO users(number, date) VALUES ('{user_number}', '{user_date}') ")
                    con.commit()
                    con.close()

                    self.send_message(message.chat.id, "Информация сохранена!")
                elif message_text.startswith("%get"):
                    match_message = re.match(GET_PATTERN, message_text)

                    if not match_message:
                        self.send_message(message.chat.id, "Неверный формат сообщения :<")
                        return
                    date = match_message.groups()[0]

                    con = sqlite3.connect("database.db")
                    cur = con.cursor()
                    cur.execute(f"SELECT number FROM users WHERE date = '{date}'")
                    records = cur.fetchall()
                    con.commit()
                    con.close()
                    text = "Вот все номера с данной датой рождения:\n"
                    for record in records:
                        print(record)
                        text += f"{record[0]}\n"
                    self.send_message(message.chat.id, text)
                elif message_text == "%all":
                    con = sqlite3.connect("database.db")
                    cur = con.cursor()
                    cur.execute(f"SELECT date FROM users")
                    records = cur.fetchall()
                    con.commit()
                    con.close()
                    text = "Вот все записанные даты рождения:\n"
                    for record in records:
                        print(record)
                        text += f"{record[0]}\n"
                    self.send_message(message.chat.id, text)
                elif message_text == "%delete":
                    con = sqlite3.connect("database.db")
                    cur = con.cursor()
                    cur.execute(f"DELETE FROM users")
                    con.commit()
                    con.close()
                    self.send_message(message.chat.id, "Вся информация удалена!")
                    
            except Exception as e:
                self.send_message(message.chat.id, "Что-то пошло не так :<")
                print("Ошибка:", e)

    def run(self):
        self.infinity_polling()


bot = Bot()
bot.run()