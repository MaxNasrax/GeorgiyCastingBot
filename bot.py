from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8152864149:AAFJ71fSCbr4IM2L9Apr2hOmBNpFK2zYDJQ"

LINK_VIZITKA = "https://disk.yandex.ru/i/1JxmA-CTDApqUQ"
LINK_PHOTO    = "https://disk.yandex.ru/d/g_3WZ10yVpiqEQ"
LINK_SHOWREEL = "https://disk.yandex.ru/i/u54rK8NboOGfuA"
LINK_ANKETA   = "https://disk.yandex.ru/i/Jhas-_tmiUO9ng"

LINK_TELEGRAM = "https://t.me/Goga_top"
LINK_EMAIL    = "https://mail.google.com/mail/?view=cm&fs=1&to=gogatop65@gmail.com"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎬 Визитка (видео)", url=LINK_VIZITKA)],
        [InlineKeyboardButton("📷 Фото", url=LINK_PHOTO)],
        [InlineKeyboardButton("🎞️ Шоурил", url=LINK_SHOWREEL)],
        [InlineKeyboardButton("📝 Анкета", url=LINK_ANKETA)],
        [
            InlineKeyboardButton("💬 Телеграм", url=LINK_TELEGRAM),
            InlineKeyboardButton("📧 Почта", url=LINK_EMAIL)
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    text = (
        "Привет! 👋\n\n"
        "Я — *Георгий Тополага*, актёр театра, кино и телевидения.\n"
        "Здесь ты можешь быстро получить мою актёрскую информацию, шоурил и контакты.\n\n"
        "_Выбери нужный раздел ниже:_"
    )

    await update.message.reply_text(text, reply_markup=reply_markup, parse_mode="Markdown")

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("GeorgiyCastingBot запущен…")
    app.run_polling()

if __name__ == "__main__":
    main()
