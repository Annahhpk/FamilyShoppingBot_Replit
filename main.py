# from keep_alive import keep_alive
# import os
# from telegram import (
#     Update,
#     InlineKeyboardButton,
#     InlineKeyboardMarkup,
#     BotCommand
# )
# from telegram.ext import (
#     Application,
#     CommandHandler,
#     MessageHandler,
#     CallbackQueryHandler,
#     ContextTypes,
#     filters
# )

# # Конфигурация
# TOKEN = os.environ['BOT_TOKEN']
# LIST_FILE = "shopping_list.txt"

# # Команды для меню бота
# COMMANDS = [
#     BotCommand("start", "Запустить бота"),
#     BotCommand("add", "Добавить продукт"),
#     BotCommand("list", "Показать список"),
#     BotCommand("clear", "Очистить список")
# ]

# async def post_init(application: Application) -> None:
#     """Установка команд меню бота"""
#     await application.bot.set_my_commands(COMMANDS)

# async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
#     """Обработка команды /start"""
#     #await update.message.reply_text(
#     if update.message:
#         await update.message.reply_text(
#             "🏪 Семейный список покупок\n\n"
#             "Доступные команды:\n"
#             "/add - Добавить продукт\n"
#             "/list - Показать список\n"
#             "/clear - Очистить список\n\n"
#             "Или просто напишите название продукта, чтобы добавить его!"
#         )


# async def add_item(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
#     """Добавление продукта в список"""
#     if update.message and update.message.text:
#         text = update.message.text.strip()
#     else:
#         return

#     if update.message.text.startswith('/add'):
#         if not context.args:
#             await update.message.reply_text("Укажите продукт: /add яблоки")
#             return
#         text = " ".join(context.args)

#     with open(LIST_FILE, "a", encoding="utf-8") as f:
#         f.write(f"{text}\n")

#     await update.message.reply_text(f"✅ Добавлено: {text}")
    
# async def show_list(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
#     """Отображение списка с кнопками удаления"""
#     try:
#         with open(LIST_FILE, "r", encoding="utf-8") as f:
#             items = [line.strip() for line in f.readlines() if line.strip()]
#     except FileNotFoundError:
#         items = []

#     if not items:
#         if update.message:
#             await update.message.reply_text("📭 Список покупок пуст!")
#         elif update.callback_query:
#             await update.callback_query.answer()
#             await update.callback_query.edit_message_text("📭 Список покупок пуст!")
#         else:
#             print("Unexpected error: Neither message nor callback_query.")
#         return

#     keyboard = [
#         [InlineKeyboardButton(f"❌ {item}", callback_data=f"remove_{i}")]
#         for i, item in enumerate(items)
#     ]

#     reply_markup = InlineKeyboardMarkup(keyboard)
#     if update.message:
#         await update.message.reply_text("🛒 Список покупок:", reply_markup=reply_markup)
    

# async def clear_list(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
#     """Очистка всего списка"""
#     open(LIST_FILE, "w", encoding="utf-8").close()
#     if update.message:
#         await update.message.reply_text("🧹 Список очищен!")

# async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
#     """Обработка нажатий кнопок"""
#     query = update.callback_query
#     if query:
#         await query.answer()
#         if query and query.data and query.data.startswith("remove_"):
#         #if query.data.startswith("remove_"):
#             index = int(query.data.split("_")[1])

#             with open(LIST_FILE, "r", encoding="utf-8") as f:
#                 items = [line.strip() for line in f.readlines() if line.strip()]

#             if 0 <= index < len(items):
#                 removed = items.pop(index)

#                 with open(LIST_FILE, "w", encoding="utf-8") as f:
#                     f.write("\n".join(items))

#                 await query.edit_message_text(
#                     text=f"Удалено: {removed}\n\nОбновлённый список:",
#                     reply_markup=InlineKeyboardMarkup([
#                         [InlineKeyboardButton(f"❌ {item}", callback_data=f"remove_{i}")]
#                         for i, item in enumerate(items)
#                     ])
#                 )
#             else:
#                 await query.edit_message_text("⚠️ Элемент не найден!")
    
# # Запуск Flask-сервера для предотвращения сна
# keep_alive()

# # Ваш основной код бота
# #if __name__ == '__main__':
# #    main()  # Или application.run_polling()
    
# def main() -> None:
#     """Запуск бота"""
#     # Создаём файл списка, если его нет
#     open(LIST_FILE, "a", encoding="utf-8").close()

#     # Создаём Application
#     application = Application.builder().token(TOKEN).post_init(post_init).build()

#     # Регистрируем обработчики
#     application.add_handler(CommandHandler("start", start))
#     application.add_handler(CommandHandler("list", show_list))
#     application.add_handler(CommandHandler("add", add_item))
#     application.add_handler(CommandHandler("clear", clear_list))
#     application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, add_item))
#     application.add_handler(CallbackQueryHandler(button_click))

#     # Запускаем бота
#     application.run_polling(allowed_updates=Update.ALL_TYPES)

# if __name__ == '__main__':
#     main()


import os
import logging
from tinydb import TinyDB, Query
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    BotCommand
)
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters
)
from keep_alive import keep_alive # Импортируем функцию для поддержания бота в активном состоянии

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Конфигурация
TOKEN = os.environ['BOT_TOKEN']
DB_FILE = "shopping_list.json" # Используем JSON-файл для TinyDB
db = TinyDB(DB_FILE, encoding='utf-8') # Инициализируем TinyDB
Item = Query() # Объект запроса для TinyDB

# Команды для меню бота
COMMANDS = [
    BotCommand("start", "Запустить бота"),
    BotCommand("add", "Добавить продукт"),
    BotCommand("list", "Показать список"),
    BotCommand("clear", "Очистить список")
]

async def post_init(application: Application) -> None:
    """Установка команд меню бота"""
    await application.bot.set_my_commands(COMMANDS)
    logger.info("Команды бота установлены.")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработка команды /start"""
    # update.message всегда будет присутствовать для CommandHandler
       
    if update.message:
        await update.message.reply_text(
            "🏪 Семейный список покупок\n\n"
            "Доступные команды:\n"
            "/add - Добавить продукт\n"
            "/list - Показать список\n"
            "/clear - Очистить список\n\n"
            "Или просто напишите название продукта, чтобы добавить его!"
        )

    if update.effective_user:
        logger.info(f"Получена команда /start от пользователя         {update.effective_user.id}")
    else:
        logger.info("Получена команда /start от неизвестного пользователя")
    

async def add_item(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Добавление продукта в список"""
    text_to_add = ""

    # Проверяем, была ли это команда /add или просто текст
    if update.message and update.message.text and update.message.text.startswith('/add'):
        if not context.args:
            await update.message.reply_text("Укажите продукт: /add яблоки")

            logger.info(f"Пользователь {update.effective_user.id} вызвал /add без аргументов.") if update.effective_user else logger.info("Пользователь вызвал /add без аргументов (ID не определен).")
            
            return
        text_to_add = " ".join(context.args).strip()
    
    else:
        # Это обычное сообщение (фильтр filters.TEXT & ~filters.COMMAND)
        if update.message and update.message.text:
            text_to_add = update.message.text.strip()
        else:
            return

    if not text_to_add:
        # Если после обработки текст пуст (например, были только пробелы)

        if update.message:
            await update.message.reply_text("Что-то пошло не так. Пожалуйста, укажите продукт.")

        logger.warning(f"Пустой текст для добавления от пользователя {update.effective_user.id if update.effective_user else 'unknown'}")
        
        return

    # Добавляем в TinyDB. Каждый элемент - это словарь с ключом 'name'.
    db.insert({'name': text_to_add})
    await update.message.reply_text(f"✅ Добавлено: {text_to_add}")

    logger.info(f"Добавлен продукт '{text_to_add}' пользователем {update.effective_user.id}") if update.effective_user else logger.info(f"Добавлен продукт '{text_to_add}' пользователем (ID не определен)")

def _get_shopping_list_items():
    """Вспомогательная функция для получения списка покупок из БД."""
    return [item['name'] for item in db.all()]

def _build_keyboard(items):
    """Вспомогательная функция для создания клавиатуры."""
    return InlineKeyboardMarkup([
        [InlineKeyboardButton(f"❌ {item}", callback_data=f"remove_{i}")]
        for i, item in enumerate(items)
    ])

async def show_list(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Отображение списка с кнопками удаления"""
    items = _get_shopping_list_items()

    if not items:
        message_text = "📭 Список покупок пуст!"
        # Если вызов пришел от сообщения (например, /list)
        if update.message:
            await update.message.reply_text(message_text)
        # Если вызов пришел от callback_query (например, после удаления последнего элемента)
        elif update.callback_query:
            await update.callback_query.answer() # Важно ответить на callback query
            await update.callback_query.edit_message_text(message_text)

        logger.info(f"Список пуст для пользователя {update.effective_user.id}") if update.effective_user else logger.info("Список пуст для неизвестного пользователя")
        
        return

    reply_markup = _build_keyboard(items)
    # Если вызов пришел от сообщения
    if update.message:
        await update.message.reply_text("🛒 Список покупок:", reply_markup=reply_markup)
    # Если вызов пришел от callback_query
    elif update.callback_query:
        # При редактировании сообщения важно, чтобы текст был в `text` аргументе.
        # reply_markup также передается, чтобы обновить кнопки.
        await update.callback_query.edit_message_text(
            text="🛒 Список покупок:",
            reply_markup=reply_markup
        )

    logger.info(f"Список показан пользователю {update.effective_user.id}") if update.effective_user else logger.info("Список показан пользователю (ID не определен)")

async def clear_list(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Очистка всего списка"""
    db.truncate() # Очищает всю базу данных TinyDB


    if update.message:
        await update.message.reply_text("🧹 Список очищен!")
    if update.effective_user:
        logger.info(f"Список очищен пользователем {update.effective_user.id}")
    else:
        logger.info("Список очищен (пользователь не определен)")
    

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработка нажатий кнопок"""

    query = update.callback_query
    if query:
        await query.answer() # Важно ответить на callback_query, чтобы убрать "часики" с кнопки

    if query and query.data and query.data.startswith("remove_"):
        try:
            index_to_remove = int(query.data.split("_")[1])
        except (ValueError, IndexError):
            logger.error(f"Неверный формат callback_data: {query.data}")
            await query.edit_message_text("⚠️ Ошибка при удалении элемента.")
            return

        items = _get_shopping_list_items()
        if 0 <= index_to_remove < len(items):
            removed_item_name = items[index_to_remove]

            # Удаляем элемент из TinyDB по его имени (первое вхождение)
            # Внимание: если у вас несколько одинаковых товаров, это удалит только первый
            # Более надежно было бы хранить уникальные ID или использовать Query
            db.remove(Item.name == removed_item_name)

            logger.info(f"Удален продукт '{removed_item_name}' по индексу {index_to_remove} пользователем {update.effective_user.id}") if update.effective_user else logger.info(f"Удален продукт '{removed_item_name}' по индексу {index_to_remove} пользователем (ID не определен)")

            # Пересобираем список и клавиатуру
            updated_items = _get_shopping_list_items()
            if updated_items:
                updated_markup = _build_keyboard(updated_items)
                await query.edit_message_text(
                    text=f"Удалено: {removed_item_name}\n\n🛒 Обновлённый список:",
                    reply_markup=updated_markup
                )
            else:
                await query.edit_message_text("🗑️ Элемент удален. Список теперь пуст!")
        else:
            await query.edit_message_text("⚠️ Элемент уже был удален или не найден!")

            logger.warning(f"Пользователь {update.effective_user.id if update.effective_user else 'unknown'} попытался удалить несуществующий элемент по индексу {index_to_remove}")

    else:
        if query:
            logger.warning(f"Получен неизвестный callback_data: {query.data}")
        else:
            logger.warning("Получен update без callback_query")
    

def main() -> None:
    """Запуск бота"""
    # TinyDB создаст файл DB_FILE автоматически при первом insert/query,
    # так что явное создание файла не требуется.

    application = Application.builder().token(TOKEN).post_init(post_init).build()

    # Регистрируем обработчики
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("list", show_list))
    application.add_handler(CommandHandler("add", add_item))
    application.add_handler(CommandHandler("clear", clear_list))
    # Обработчик для любого текста, который не является командой
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, add_item))
    application.add_handler(CallbackQueryHandler(button_click))

    # Запускаем Flask-сервер для предотвращения сна
    keep_alive()
    logger.info("Flask-сервер для keep-alive запущен.")

    # Запускаем бота
    logger.info("Бот запускается...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)
    logger.info("Бот остановлен.")

if __name__ == '__main__':
    main()
