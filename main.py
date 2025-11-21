import asyncio
from os import getenv

from aiogram import Bot, Dispatcher,F
from aiogram.filters import Command
from aiogram.types import Message

TOKEN ="8533065335:AAEi0_QAvvzTJbTOA8PoWDeWAdh4ayqh36c"

dp = Dispatcher()


# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer("Assalomu alaykum men sayyoralar haqida malumot beraman📌")
    await message.answer("Sayyora tanlang: ")
    await message.answer("1.Merkuriy.")
    await message.answer("2.Venera.")
    await message.answer("3.Yer.")
    await message.answer("4.Mars.")
    await message.answer("5.Yupiter.")
    await message.answer("6.Saturn.")
    await message.answer("7.Uran.")
    await message.answer("8.Neptun.")



@dp.message(F.text=="3")
async def command_start_handler(msg: Message) -> None:
    await msg.answer("Yer inson yashaydigan yagona sayyora bo‘lib, unda hayot mavjud bo‘lishi uchun barcha sharoitlar yetarli: yetarli suv, kislorodga boy atmosfera, qulay harorat va himoya qatlamlari. Yerning yagona tabiiy yo‘ldoshi — Oyning tortish kuchi dengiz suvlarini ko‘tarilish-tushishiga ta’sir qiladi.")

@dp.message(F.text=="6")
async def command_start_handler(msg: Message) -> None:
    await msg.answer("Saturn sayyorasi — Quyosh tizimidagi oltinchi sayyora bo‘lib, o‘zining ulkan halqalari bilan mashhur. U gaz gigantlari turiga kiradi, ya’ni asosan vodorod va geliy gazlaridan tashkil topgan.Saturn Quyoshdan o‘rtacha 1,43 milliard kilometr uzoqlikda joylashgan. Uning bir marta Quyosh atrofida aylanishi 29,5 yil, o‘z o‘qi atrofida esa 10,7 soatda sodir bo‘ladi.Sayyoraning diametri 120 536 km atrofida bo‘lib, bu uni Quyosh tizimidagi ikkinchi eng katta sayyoraga aylantiradi (Yupiterdan keyin).Saturnning eng ajralib turadigan jihati — uning muz va chang zarralaridan iborat halqalari. Bu halqalar milliardlab kichik zarrachalardan tuzilgan bo‘lib, teleskop orqali ham ko‘rinadi.")

@dp.message(F.text=="4")
async def command_start_handler(msg: Message) -> None:
    await msg.answer("Mars sayyorasi — Quyosh tizimidagi to‘rtinchi sayyora bo‘lib, “Qizil sayyora” nomi bilan mashhur. Bu nom unga sathidagi temir oksidlari (zang) sababli qizg‘ish tus bergani uchun berilgan.Mars Quyoshdan o‘rtacha 227 million kilometr uzoqlikda joylashgan. U Quyosh atrofida 687 kunda bir marta aylanadi, ya’ni Marsda bir yil Yerdagidan deyarli ikki baravar uzun. O‘z o‘qi atrofida esa 24,6 soatda aylanadi, bu esa Yer sutkasiga juda yaqin.Sayyora yuzasi tog‘lar, vodiylar va qadimiy daryo izlariga boy. Marsda Quyosh tizimidagi eng baland tog‘ — Olimp tog‘i (Olympus Mons) joylashgan bo‘lib, u 27 kilometr balandlikka ega.")

@dp.message(F.text=="5")
async def command_start_handler(msg: Message) -> None:
    await msg.answer("Yupiter — Quyosh sistemasidagi eng katta sayyora hisoblanadi. U Quyoshdan beshinchi bo‘lib joylashgan. Yupiter asosan vodorod va geliy gazlaridan tashkil topgan bo‘lib, uning qattiq siri yo‘q. Sayyoraning diametri Yer diametridan 11 baravar katta, massasi esa 318 baravar og‘ir. Yupiterda juda kuchli shamollar va katta bo‘ronlar mavjud, ulardan eng mashhuri — “Buyuk Qizil Dog‘” deb ataluvchi ulkan bo‘ron. Yupiterning 90 dan ortiq yo‘ldoshi bor, eng yiriklari — Io, Yevropa, Ganimed va Kallisto. Bu sayyora Quyosh tizimining eng ulkan va eng qudratli sayyoralaridan biridir.")

@dp.message(F.text=="1")
async def command_start_handler(msg: Message) -> None:
    await msg.answer("Merkuriy Quyoshga eng yaqin sayyora bo‘lib, Quyosh nuri uni juda kuchli qizdiradi. Sayyora juda kichik, atmosferasi esa juda yupqa yoki deyarli yo‘q. Shuning uchun kunduzgi harorat +430°C gacha ko‘tarilsa, tunda −180°C gacha tushadi. Mars yuzasida ko‘plab kraterlar bo‘lib, ular milliardlab yillar davomida meteorlar urilishi natijasida hosil bo‘lgan.")

@dp.message(F.text=="2")
async def command_start_handler(msg: Message) -> None:
    await msg.answer("Venera Quyosh tizimining eng issiq sayyorasi hisoblanadi. Sababi — uning qalin atmosferasi issiqlikni tutib qoladi. Yuzaki harorat +470°C atrofida bo‘lib, qo‘ydan eritadigan darajada issiq. Atmosfera asosan karbonat angidrid gazidan iborat. Venerani ko‘pincha “Tong yulduzi” yoki “Kechki yulduz” deb atashadi, chunki Yer osmonida juda yorqin ko‘rinadi.")


@dp.message(F.text == "7")
async def command_start_handler(msg: Message) -> None:
    await msg.answer("Uran “muz gigantlari”dan biri bo‘lib, tarkibida muzlashgan suv, metan va ammiak ko‘p. Eng qiziq tomoni — Uran o‘z o‘qi bo‘ylab deyarli yonboshlab aylanishi. Bu Quyosh tizimida takrorlanmaydigan hodisa. Metan gazi tufayli Uran ko‘k-yashil rangda ko‘rinadi.")

@dp.message(F.text=="8")
async def command_start_handler(msg: Message) -> None:
    await msg.answer("Neptun Quyosh tizimidagi eng uzoq va eng sovuq sayyoradir. Uning atmosferasida kuchli shamollar bo‘lib, ular Quyosh tizimidagi eng tez shamollar — 2000 km/soatgacha yetadi. Neptun ham muz gigantiga kiradi va ko‘k rangini metan gazidan oladi.")






async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
