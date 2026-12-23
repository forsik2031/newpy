from datetime import datetime
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command, CommandStart
from keyboards.reply import main_menu

router = Router()

ZAMIN_IMG = "https://img.magnific.com/free-vector/cute-bot-say-users-hello-chatbot-greets-online-consultation_80328-195.jpg"


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("Assalomu alaykum! Botga xush kelibsiz, nima kerak?", reply_markup=main_menu)


@router.message(Command("zamin"))
async def get_photo(message: Message):
    await message.answer_photo(ZAMIN_IMG,
                               caption="Zamin maktabi Tashkent, Yangihayot District,\nSergeli metro station, ☎️ +998 55 510 2202")


@router.message(Command("help"))
async def command_help(message: Message):
    await message.answer("Salom, sizga nima yordam bera olaman!")


@router.message(Command("time"))
async def time(message: Message):
    await message.reply(str(datetime.now()))
