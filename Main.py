import telebot
​API_TOKEN = 9110035427:AAGYSNk4f2CDQiMyuW4km_5SrvApdz8cgn4
bot = telebot.TeleBot(API_TOKEN)
​@bot.message_handler(commands=['start'])
def send_welcome(message):
bot.reply_to(message, "হ্যালো! আমি আপনার নতুন বট।")
​bot.polling()
