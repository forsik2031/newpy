from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📚 Kurslar"), KeyboardButton(text="ℹ️ Biz haqimizda")],
        [KeyboardButton(text="📞 Aloqa")]
    ],
    resize_keyboard=True,
    input_field_placeholder="Bo'limni tanlang"
)

contact_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📱 Raqam yuborish", request_contact=True)]
    ],
    resize_keyboard=True
)
