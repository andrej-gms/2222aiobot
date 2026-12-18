from aiogram import Router,types,F
from aiogram.filters import Command
from aiogram.types import Message,ReplyKeyboardMarkup,KeyboardButton,InlineKeyboardMarkup,InlineKeyboardButton,FSInputFile
# callback_query
from forms.user import Form 
from aiogram.fsm.context import FSMContext
from aiogram import Bot 
from aiogram.types import FSInputFile
import aiohttp
import aiosqlite
from aiogram import Bot
import asyncio
router = Router()

# работа с подписками
subscribers = set()
async def notifier(bot:Bot):
    while True:
        if subscribers:
            for user_id in list(subscribers):
                try:
                    await bot.send_message(user_id ,'ваше стандартное сообщение')
                except Exception:
                    pass
        await asyncio.sleep(10)      


@router.message(Command('start'))
async def start(message:Message):
    await message.answer(
        'привет'
        "я могу помочь с рассылкой"
        "команды "
        "/subscribe\n"
        "/unsubscribe\n"
        "/subscribers\n"
    )
@router.message(Command('subscribe'))
async def subscribe (message:Message):
    user_id= message.from_user.id
    subscribers.add(user_id)
    await message.answer('вы подписаны')

@router.message(Command('unsubscribe'))
async def unsubscribe (message:Message):
    user_id= message.from_user.id
    subscribers.discard(user_id)
    await message.answer('вы чушпан')

@router.message(Command('subscribers'))
async def subscribers_cmd (message:Message):
    if not subscribers:
        await message.answer('пока никого нет' )
        return
    text = 'подписчики - \n'
    for uid  in subscribers:
        text += f'{uid}\n'
    await message.answer(text )
# работа с подписками 

# начало работы с базой данных
# DB_NAME = "itproger.sql"

# async def init_db():
#     async with aiosqlite.connect(DB_NAME) as db:
#         await db.execute("""
#             CREATE TABLE IF NOT EXISTS users (
#                 id INTEGER PRIMARY KEY,
#                 full_name TEXT,
#                 age INTEGER
#             )
#         """)
#         await db.commit()

# async def add_user(full_name, age):
#     async with aiosqlite.connect(DB_NAME) as db:
#         await db.execute("INSERT INTO users(full_name, age) VALUES(?, ?)", (full_name, age))
#         await db.commit()

# async def get_users():
#     async with aiosqlite.connect(DB_NAME) as db:
#         cursor = await db.execute("SELECT full_name, age FROM users")
#         result = await cursor.fetchall()
#         return result

# @router.message(Command("start"))
# async def start(message: Message):
#     # Вызов создания БД
#     await init_db() 
#     await message.answer("Привет!\nПропишите команду: /reg AGE")

# @router.message(Command("reg"))
# async def reg(message: Message):
#     parts = message.text.strip().split()
    
#     if len(parts) != 2 or not parts[1].isdigit():
#         await message.answer("Введите команду верно")
#         return
        
#     await add_user(message.from_user.full_name, int(parts[1]))
#     await message.answer("Все готово!")

# @router.message(Command("users"))
# async def users(message: Message):
#     users = await get_users()
    
#     if not users:
#         await message.answer("В базе нет пользователей")
#         return
        
#     text = "Пользователи в базе:\n\n"
#     for full_name, age in users:
#         text += f"- {full_name} - <code>{age}</code>\n"
        
#     await message.answer(text, parse_mode="HTML")
# конец работы с базой данных


    # работа с сервером 
# # Функция запроса к FakeStoreAPI
# async def get_product(product_id):
#     url = f"https://fakestoreapi.com/products/{product_id}"
    
#     # Добавляем таймаут, чтобы бот не ждал ответа вечно
#     timeout = aiohttp.ClientTimeout(total=15)
    
#     async with aiohttp.ClientSession(connector=aiohttp.TCPConnector(ssl=False), timeout=timeout) as session:
#         async with session.get(url) as resp:
#             if resp.status == 404:
#                 return None
#             data = await resp.json()
#             return data

# # Обработчик команды /start
# @router.message(Command("start"))
# async def start(message: Message):
#     await message.answer("привет рость, примеры команд. /product ID")

# # Обработчик команды /product
# @router.message(Command("product"))
# async def get_product_cmd(message: Message):
#     parts = message.text.strip().split()
    
#     if len(parts) != 2:
#         await message.answer("используйте product 1 ")
#         return
        
#     product_id = parts[1]
    
#     if not product_id.isdigit():
#         await message.answer("используйте /product 1")
#         return
        
#     await message.answer(f"ищу товар с айди {product_id}")
    
#     try:
#         product = await get_product(int(product_id))
#     except Exception as e:
#         print(f"!!! ОШИБКА ПРИ ЗАПРОСЕ: {e}")
#         await message.answer('не удалось обратиться к серверу')
#         return
        
#     if product is None:
#         await message.answer('такого товара нет')
#         return
        
#     title = product.get('title', "без названия")
#     price = product.get('price', "без названия")
#     description = product.get('description', "без названия")
#     category = product.get('category', "без названия")
    
#     text = (
#         f"{title}\n"
#         f"категория {category}\n"
#         f"цена {price}\n"
#         f"описание {description}\n"
#     )
    
#     # --- ИСПРАВЛЕНИЕ: Отправляем фото в блоке try-except ---
#     try:
#         photo = FSInputFile("no-image.png")
#         await message.answer_photo(photo=photo, caption=text)
#     except Exception as e:
#         # Если картинка не нашлась, выводим ошибку в консоль и шлем хотя бы текст
#         print(f"!!! ОШИБКА С КАРТИНКОЙ: {e}")
#         await message.answer(text + "\n\n(⚠️ Фото не отправлено, проверьте файл no-image.png)")
          



          
            # работа с анктетой и базой данных
# async def start(message:Message, state:FSMContext ):
#     await state.clear()
#     await message.answer ("заполните анктеу \n Введите вaше имя ")
#     await state.set_state(Form.name)

# @router.message(Command("Cancel"))
# async def cancel_form (message:Message ,state: FSMContext):
#     await state.clear()
#     await message.answer("анкета отклонена")

# @router.message(Form.name, F.text)
# async def procces_name(message:Message ,state:FSMContext):
#     await state.update_data(name = message.text)  
#     await message.answer ("отлично   \n а теперь введите ваш номер телефона")
#     await state.set_state(Form.phone_number)

# @router.message(Form.phone_number, F.text)



# async def procces_number(message:Message ,state:FSMContext):
#     if not message.text.isdigit():
#         await message.answer("возраст должен быть числом")
#         return 
#     if int(message.text) < 1 or int(message.text) >100:
#         await message.answer ("возраст должен быть от 0 до 100 ")
#         return 
#     await state.update_data(phone_number =int(message.text))
#     await message.answer ("отлично   \n а теперь введите ваш email")
#     await state.set_state(Form.email)

# @router.message(Form.email, F.text)
# async def procces_email(message:Message ,state:FSMContext):
#     email_text= message.text
#     if "@" not in email_text or "." not in email_text:
#         await message.answer("некоректный email")
#         return 
#     await state.update_data(email = email_text)
#     data= await state.get_data()
#     name = data["name"]
#     phone_number = data["phone_number"]
#     email = data ["email"]
#     await message.answer (f"отлично \nвот все ваши данные:\nИмя:{name}\nтелефон +7{phone_number} \nпочта {email}" )
#     await state.clear()

# @router.message(F .animation)
# async def procces_animation(message:Message):
#     animation= message.animation
#     await message.answer (f"вы отправили animation \nid вашего animation <code>{animation.file_id}</code> ",parse_mode="HTML")
#     await message.answer_animation(animation.file_id, caption="вот ваше animation  ")

# @router.message(F.document)
# async def procces_document(message:Message, bot:Bot):
#     document = message.document 
#     file_id = document.file_id

#     file = await bot.get_file(file_id)
#     file_path = file.file_path

#     local_path = f'downloads/{document.file_name}'

#     await bot.download_file(file_path, destination=local_path)

#     await message.answer("файл сохранен")

# @router.message(Command("file"))
# async def send_file(message:Message):
#     file = FSInputFile('files/example.txt')
#     await message.answer_document(file)

            # работа с клавиатурой 

# def get_keyBoard():
#     keyboard = ReplyKeyboardMarkup(
#         keyboard= [
#             [KeyboardButton(text="о боте")],
#             [KeyboardButton(text = "старт"),KeyboardButton(text="помощь")]
#         ],
#     resize_keyboard=True
#     )
#     return keyboard

# def get_inlineKeyBoard():
#     keyboard = InlineKeyboardMarkup(
#         inline_keyboard = [
#             [InlineKeyboardButton(text="открыть сайт", url=("https://www.youtube.com/watch?v=QlQlH-PRQBU"))],
#             [InlineKeyboardButton(text = "подробнее",callback_data="info_more")]
#         ]
#     )
#     return keyboard

# @router.callback_query(lambda c: c.data == "info_more")
# async def proces_more_info(callback:callback_query):
#     await callback.message.answer("вот более подробная информация ")
#     await callback.answer()

# @router.message(Command("start"))
# @router.message(F.text.lower() == "старт")
# async def start (message: types.Message):
#     await message.answer("Привет! Бот успешно запущен и работает.\n/Доступные компанды:\n/help\n/About")
    
# @router.message(Command("help"))
# async def help(message: types.Message):
#     await message.answer("Поможет только бог",
#     reply_markup=  get_keyBoard())

# @router.message(Command("About"))
# async def About(message: types.Message):
#     await message.answer("Про нас",reply_markup=get_inlineKeyBoard())

# @router.message()
# async def mess(message: types.Message):
#     await message.answer("text message")