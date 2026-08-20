import os
import logging

logging.basicConfig(level=logging.INFO)

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHANNEL_USERNAME = os.environ["CHANNEL_USERNAME"]
CHANNEL_LINK = os.environ["CHANNEL_LINK"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("🔍 Перевірити підписку", callback_data="check_sub")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Привіт! Щоб отримати доступ, підпишіться на наш канал.\n\n"
        f"👉 {CHANNEL_LINK}\n\n"
        "Після підписки натисніть кнопку нижче.",
        reply_markup=reply_markup
    )


async def check_subscription(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    try:
        member = await context.bot.get_chat_member(chat_id=CHANNEL_USERNAME, user_id=user_id)
        status = member.status
        if status in ("member", "administrator", "creator"):
            await query.edit_message_text(
                "✅ Ви підписані на канал! Доступ відкрито.\n\nДякуємо за підписку!"
            )
        else:
            keyboard = [[InlineKeyboardButton("🔄 Перевірити ще раз", callback_data="check_sub")]]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(
                "❌ Ви ще не підписані на канал.\n\n"
                f"Підпишіться тут: {CHANNEL_LINK}\n\n"
                "Після підписки натисніть кнопку нижче.",
                reply_markup=reply_markup
            )
    except Exception:
        await query.edit_message_text("⚠️ Помилка перевірки. Спробуйте пізніше.")


def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(check_subscription, pattern="^check_sub$"))
    print("Бот запущений!")
    app.run_polling()


if __name__ == "__main__":
    main()
