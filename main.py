from telegram import Bot
from apscheduler.schedulers.blocking import BlockingScheduler
import os

TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

bot = Bot(token=TOKEN)

def remind():
    bot.send_message(
        chat_id=CHAT_ID,
        text="⏰ 已过去1小时，请查看工作！"
    )

scheduler = BlockingScheduler()

scheduler.add_job(
    remind,
    trigger="interval",
    hours=1
)

# 启动时发送一次
remind()

scheduler.start()
