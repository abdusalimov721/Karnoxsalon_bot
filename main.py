import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = "8280066751:AAG8QmcoFpd1u3NiySflQFJPB4Y8cqEmom8"
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🚘 Avtomobillar", callback_data="cars"),
            InlineKeyboardButton(text="💰 Narxlar", callback_data="prices")
        ],
        [
            InlineKeyboardButton(text="📞 Aloqa", callback_data="contact"),
            InlineKeyboardButton(text="ℹ️ Biz haqimizda", callback_data="about")
        ],
        [
            InlineKeyboardButton(text="⚙️ Sozlamalar", callback_data="settings")
        ]
    ])

def back_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔙 Orqaga", callback_data="back")]
    ])

def settings_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🌐 Tilni tanlash", callback_data="language"),
            InlineKeyboardButton(text="🔔 Bildirishnomalar", callback_data="notifications")
        ],
        [
            InlineKeyboardButton(text="🔙 Orqaga", callback_data="back")
        ]
    ])

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    text = (
        "🚗 <b>Assalomu alaykum!</b>\n"
        "Karnox avtosalon botiga xush kelibsiz!\n\n"
        "Quyidagi menyudan tanlang 👇"
    )
    await message.answer(text, reply_markup=main_menu(), parse_mode="HTML")

@dp.callback_query(F.data == "back")
async def back_handler(callback: types.CallbackQuery):
    await callback.message.edit_text("🏠 Asosiy menyu:", reply_markup=main_menu())
    await callback.answer()

@dp.callback_query(F.data == "cars")
async def cars_handler(callback: types.CallbackQuery):
    car_menu = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🚙 Chevrolet", callback_data="chevrolet")],
        [InlineKeyboardButton(text="🚗 Kia", callback_data="kia")],
        [InlineKeyboardButton(text="🚘 Toyota", callback_data="toyota")],
        [InlineKeyboardButton(text="🔙 Orqaga", callback_data="back")]
    ])
    await callback.message.edit_text("Tanlang:", reply_markup=car_menu)
    await callback.answer()

@dp.callback_query(F.data.in_({"chevrolet", "kia", "toyota"}))
async def brand_handler(callback: types.CallbackQuery):
    brand = callback.data.capitalize()
    await callback.message.edit_text(
        f"🚘 <b>{brand}</b> modellari:\n\n"
        "1️⃣ Malibu — $28,000\n"
        "2️⃣ Tracker — $24,500\n"
        "3️⃣ Cobalt — $16,200\n\n"
        "Batafsil ma'lumot uchun operator bilan bog‘laning.",
        reply_markup=back_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@dp.callback_query(F.data == "prices")
async def prices_handler(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "💰 <b>Umumiy narxlar oralig‘i:</b>\n"
        "- Byudjet klass: $10,000–$18,000\n"
        "- O‘rta klass: $18,000–$30,000\n"
        "- Premium klass: $30,000+\n\n"
        "🚗 Tanlang, sizga mos mashinani topamiz!",
        reply_markup=back_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@dp.callback_query(F.data == "contact")
async def contact_handler(callback: types.CallbackQuery):
    contact_menu = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💬 Operator bilan yozishish", url="https://t.me/Muhammad_ali_721")],
        [InlineKeyboardButton(text="📱 Instagram", url="https://www.instagram.com/mister_abdusalimov/?hl=ru")],
        [InlineKeyboardButton(text="▶️ YouTube", url="https://youtube.com/@muhammad_ali_721?si=TJOIojuBSfw3tM7Q")],
        [InlineKeyboardButton(text="📘 Facebook", url="https://facebook.com/avtosalon_uz")],
        [InlineKeyboardButton(text="🔙 Orqaga", callback_data="back")]
    ])
    await callback.message.edit_text(
        "📞 <b>Bog‘lanish uchun:</b>\n"
        "📱 Telefon: <b>+998 95 149 77 67</b>\n"
        "📍 Manzil: Toshkent, Chilonzor 5\n\n"
        "🌐 Quyidagi ijtimoiy tarmoqlarda bizni kuzating 👇",
        reply_markup=contact_menu,
        parse_mode="HTML"
    )
    await callback.answer()

@dp.callback_query(F.data == "about")
async def about_handler(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "ℹ️ <b>Biz haqimizda:</b>\n"
        "Biz 10 yildan ortiq tajribaga ega avtosalonmiz.\n"
        "Xorijdan olib kelingan sifatli avtomobillarni taklif qilamiz.",
        reply_markup=back_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@dp.callback_query(F.data == "settings")
async def settings_handler(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "⚙️ <b>Sozlamalar</b>\n"
        "Quyidagi bo‘limlardan birini tanlang 👇",
        reply_markup=settings_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@dp.callback_query(F.data == "language")
async def language_handler(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "🌐 <b>Tilni tanlang:</b>\n"
        "🇺🇿 O‘zbekcha\n"
        "🇷🇺 Русский\n"
        "🇬🇧 English",
        reply_markup=back_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@dp.callback_query(F.data == "notifications")
async def notifications_handler(callback: types.CallbackQuery):
    await callback.message.edit_text(
        "🔔 <b>Bildirishnoma sozlamalari:</b>\n"
        "Hozircha ushbu funksiya ishlab chiqilmoqda.",
        reply_markup=back_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

async def main():
    print("🚀 Bot ishga tushdi!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
