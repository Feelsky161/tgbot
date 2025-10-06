import telebot
import random

# Создаем экземпляр бота
TOKEN = '8098031491:AAE18R2E6WJLQ9RXWPg88zPVlzSeIA5RcVM'  # Замените на ваш токен
bot = telebot.TeleBot(TOKEN)

# Анекдоты для бота
ANEKDOTS = [
    'Программист в магазине: "У вас есть дискеты?"',
    'Почему программисты не ходят в лес? Там слишком много багов!',
    'Жена просит мужа-программиста починить кран: "У меня нет прав администратора!"',
    'Программист и инопланетяне: "Давайте я вам установлю обновление до версии 2.0"'
]
# Словарь для хранения имён пользователей
user_names = {}

# Флаг для отслеживания состояния ввода имени
waiting_for_name = {}

# Обработчик команды /start
@bot.message_handler(commands=['start'])
def start_message(message):
    user_id = message.from_user.id
    if user_id in user_names:
        bot.reply_to(message, f'Привет, {user_names[user_id]}! Напиши /commands для списка команд.')
    else:
        bot.reply_to(message, 'Привет! Я твой дружелюбный бот. Как тебя зовут?')
        waiting_for_name[user_id] = True

# Обработчик команды /commands
@bot.message_handler(commands=['commands'])
def commands_list(message):
    bot.reply_to(message, '''
Доступные команды:
/start - приветствие
/commands - список команд
/анекдот - получить случайный анекдот
/имя - узнать имя бота
/random - получить случайное число
/myname - узнать своё сохранённое имя
/setname - установить своё имя
''')

# Обработчик команды анекдот
@bot.message_handler(commands=['анекдот'])
def send_anekdot(message):
    random_anekdot = random.choice(ANEKDOTS)
    bot.reply_to(message, random_anekdot)

# Обработчик команды имя
@bot.message_handler(commands=['имя'])
def bot_name(message):
    bot.reply_to(message, 'Меня зовут Бот-Помощник!')

# Обработчик команды random
@bot.message_handler(commands=['random'])
def random_number(message):
    number = random.randint(1, 100)
    bot.reply_to(message, f'Случайное число: {number}')

# Обработчик команды узнать своё имя
@bot.message_handler(commands=['myname'])
def get_my_name(message):
    user_id = message.from_user.id
    if user_id in user_names:
        bot.reply_to(message, f'Ваше имя: {user_names[user_id]}')
    else:
        bot.reply_to(message, 'Вы ещё не указали своё имя. Используйте команду /setname')

# Обработчик команды установить имя
@bot.message_handler(commands=['setname'])
def set_name(message):
    user_id = message.from_user.id
    bot.reply_to(message, 'Пожалуйста, напишите ваше имя:')
    waiting_for_name[user_id] = True

# Обработка текстовых сообщений для установки имени
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    user_id = message.from_user.id
    if user_id in waiting_for_name and waiting_for_name[user_id]:
        if message.text and len(message.text.strip()) > 0:
            user_names[user_id] = message.text
            bot.reply_to(message, f'Приятно познакомиться, {message.text}!')
            waiting_for_name[user_id] = False
    else:
        bot.reply_to(message, 'Неизвестная команда. Напишите /commands для списка команд.')

# Запуск бота
if __name__ == '__main__':
    print('Бот запущен')
    bot.polling(none_stop=True)
