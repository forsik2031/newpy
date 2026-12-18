from datetime import datetime
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command, CommandStart

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("Assalomu alaykum! Botga xush kelibsiz, nima kerak?")


@router.message(Command("help"))
async def command_help(message: Message):
    await message.answer("Salom, sizga nima yordam bera olaman!")


@router.message(Command("time"))
async def time(message: Message):
    await message.reply(str(datetime.now()))


@router.message(F.text.lower() == "salom")
async def greeting(message: Message):
    await message.answer("Va alaykum assalom!")


@router.message(F.text.lower() == "about")
async def new(message: Message):
    await message.reply("My name is Farzona")
