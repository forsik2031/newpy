from aiogram import Router, F
from aiogram.types import Message
from keyboards.reply import contact_kb
from aiogram.types import ReplyKeyboardRemove

router = Router()


@router.message(F.text == "📚 Kurslar")
async def courses(message: Message):
    await message.answer("Kurslar ro'yxati")
    await message.answer("1. Python\n2. Java\n3. Frontend\n4. Backend")


@router.message(F.text == "ℹ️ Biz haqimizda")
async def courses(message: Message):
    await message.answer("Zamin School IT project")


@router.message(F.text == "📞 Aloqa")
async def courses(message: Message):
    await message.answer("Bo'g'lanish uchun raqamingizni yuboring", reply_markup=contact_kb)


@router.message(F.contact)
async def get_contact(message: Message):
    phone = message.contact.phone_number
    await message.answer(f"Raxmat! Raqamingiz:{phone}", reply_markup=ReplyKeyboardRemove())