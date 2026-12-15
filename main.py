import os
import asyncio
import logging
from dotenv import load_dotenv
from aiogram.types import Message
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("Assalomu alaykum nima kerak!")


@dp.message(F.text)
async def get_text(message: Message):
    if message.text == "hi" or message.text == "salom":
        await message.reply("Hi 👋 nima gap")
    elif message.text == "nima gap":
        await message.reply("nima gap 😊")
    else:
        await message.reply("😉")


async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
