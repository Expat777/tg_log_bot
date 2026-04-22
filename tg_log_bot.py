import logging
import os
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters.command import Command
from dotenv import load_dotenv
 
load_dotenv()

TOKEN = os.getenv('BOT_TOKEN')
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename= 'bot_log.txt',
    filemode= 'a',
    encoding='utf-8'
)


bot = Bot(token=TOKEN)

dp=Dispatcher()

@dp.message(Command('start'))
async def cmd_start(message: Message):
    logging.info(f'User{message.from_user.id} sent/start')
    await message.answer('Hello')

async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
    