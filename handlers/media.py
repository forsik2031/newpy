from aiogram import Router, F
from aiogram.types import Message

router = Router()

IMAGE = "https://img.magnific.com/free-photo/cheerful-woman-t-shirt-showing-thumb-up-smiling-approve-like-girl-with-short-hair-natural-look-praise-good-work-standing-white-wall_176420-34361.jpg"


@router.message(F.photo)
async def get_photo(message: Message):
    await message.answer_photo(IMAGE, caption="goodd")


@router.message(F.sticker)
async def command_sticker(message: Message):
    await message.answer_sticker("CAACAgIAAxkBAAMhayIi9nlbgVOG1MHiqlPbpkIhn7UAAoqBAAI-cXFILwwLmVPCKj09BA")


@router.message(F.text)
async def get_text(message: Message):
    text = message.text.lower().strip()

    for op in ["+", "-", "*", "/"]:
        if op in text:
            parts = text.split(op)
            if len(parts) == 2 and parts[0].strip().isdigit() and parts[1].strip().isdigit():
                a = int(parts[0].strip())
                b = int(parts[1].strip())

                if op == "+":
                    await message.reply(str(a + b))
                elif op == "-":
                    await message.reply(str(a - b))
                elif op == "*":
                    await message.reply(str(a * b))
                elif op == "/":
                    if b == 0:
                        await message.reply("0 ga bo'lish mumkin emas!")
                    else:
                        await message.reply(str(a / b))
                return

    if text == "hi":
        await message.reply("Hi 👋 nima gap")
    elif text == "nima gap":
        await message.reply("nima gap 😊")
    else:
        await message.reply("😉")


@router.message(F.text.lower() == "salom")
async def greeting(message: Message):
    await message.answer("Va alaykum assalom!")


@router.message(F.text.lower() == "about")
async def new(message: Message):
    await message.reply("My name is Farzona")
