from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters,
)
import os

TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🔍 البحث عن شخصية", callback_data="search")],
        [InlineKeyboardButton("📚 قاعدة بيانات الشخصيات", callback_data="characters")],
        [InlineKeyboardButton("🌍 العالم والمناطق", callback_data="world")],
        [InlineKeyboardButton("📜 القصة والوثائق", callback_data="lore")],
        [InlineKeyboardButton("🆕 آخر التحديثات", callback_data="updates")],
    ]

    await update.message.reply_text(
        "أهلاً بك في موسوعة Wuthering Waves العربية!\n\n"
        "اختر القسم الذي تريد استكشافه:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "search":
        context.user_data["searching"] = True
        await query.message.reply_text("🔍 اكتب اسم الشخصية التي تريد البحث عنها:")

    elif query.data == "characters":
        await query.message.reply_text("📚 قاعدة بيانات الشخصيات قيد التجهيز.")

    elif query.data == "world":
        await query.message.reply_text("🌍 قسم العالم والمناطق قيد التجهيز.")

    elif query.data == "lore":
        await query.message.reply_text("📜 قسم القصة والوثائق قيد التجهيز.")

    elif query.data == "updates":
        await query.message.reply_text("🆕 لا توجد تحديثات مضافة حالياً.")


async def search_character(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.user_data.get("searching"):
        name = update.message.text
        context.user_data["searching"] = False
        await update.message.reply_text(
            f"🔍 تبحث عن: {name}\n\n"
            "قاعدة بيانات الشخصيات ستُضاف في المرحلة القادمة."
        )


def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN is missing!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, search_character))

    app.run_polling()


if __name__ == "__main__":
    main()
