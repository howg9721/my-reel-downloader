import telebot
import yt_dlp
import os
import time

# Ab hum token direct nahi likh rahe, Koyeb se mangenge
API_TOKEN = os.getenv('BOT_TOKEN') 
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "🔥 Reel Downloader Bot Active!\nBhai link bhejo.")

@bot.message_handler(func=lambda message: "instagram.com" in message.text)
def handle_insta(message):
    url = message.text.split()[0]
    chat_id = message.chat.id
    status_msg = bot.reply_to(message, "⏳ Processing...")
    
    filename = f"video_{int(time.time())}.mp4"
    ydl_opts = {'format': 'best', 'outtmpl': filename, 'quiet': True}

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        with open(filename, 'rb') as video:
            bot.send_video(chat_id, video, caption="Lo bhai!")
        os.remove(filename)
        bot.delete_message(chat_id, status_msg.message_id)
    except Exception as e:
        bot.reply_to(message, "❌ Error: Link galat hai ya video private hai.")
        if os.path.exists(filename): os.remove(filename)

bot.polling(none_stop=True)
