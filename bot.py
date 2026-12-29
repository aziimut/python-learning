import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from dotenv import load_dotenv

from rates import get_rates

load_dotenv()

bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()
menu = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Услуги"), KeyboardButton(text="Цены")],
            [KeyboardButton(text="Контакты")],
            [KeyboardButton(text="Курс валют")],
        ],
        resize_keyboard=True,
    )

@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(f"Привет, {message.from_user.first_name}! Я учебный бот.")
    await message.answer("Выберите пункт меню:", reply_markup=menu)

@dp.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer("Это учебный бот. Используйте команды для взаимодействия.")
    await message.answer("Доступные команды:\n/start - начать работу с ботом\n/help - помощь")

@dp.message(F.text == "Услуги")
async def show_services(message: Message):
    await message.answer("Мы предлагаем следующие услуги")
    await message.answer("1. Консультации\n2. Обучение\n3. Поддержка")
    

@dp.message(F.text == "Цены")
async def show_prices(message: Message):
    await message.answer("Цены на наши услуги:\n1. Консультации - 100 грн/час\n2. Обучение - 200 грн/час\n3. Поддержка - 150 грн/час")

@dp.message(F.text == "Контакты")
async def show_contacts(message: Message):
    await message.answer("Контактная информация:\nEmail: example@email.com\nТелефон: +380123456789\nАдрес: г. Киев, ул. Примерная, 1")

@dp.message(F.text == "Курс валют")
async def show_exchange_rate(message: Message):
    result = await asyncio.to_thread(get_rates, 'USD')  # Вызываем get_rates в отдельном потоке
    if not result:
        await message.answer("Не удалось получить курс валют. Попробуйте позже.")
        return
    rate, exchange_date = result
    await message.answer(f"1 USD = {rate} грн (курс НБУ на {exchange_date})")  # Здесь можно вызвать функцию get_rates из rates.py

@dp.message()
async def fallback(message: Message):
    await message.answer("Не понял вас. Выберите пункт в меню или нажмите /help")


async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())