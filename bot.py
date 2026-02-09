import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, CommandHandler, filters
from openai import OpenAI
import os

# === ВСТАВЬ СЮДА КЛЮЧИ ===
TELEGRAM_TOKEN = "8384137365:AAE3jzom8PzNiHHE31WStyN8sXtjt-wQDtU"
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=OPENAI_API_KEY)

logging.basicConfig(level=logging.INFO)

PROMPT_TEMPLATE = """
Ты эксперт по контент-маркетингу и репакингу.

Прими следующий текст и создай:

1) TikTok / Reels сценарий (hook + основная мысль + CTA, до 60 сек)
2) Тред из 5 твитов для X (с эмодзи)
3) Email-рассылку (заголовок + лид + основной текст + CTA)

Сохрани суть, пиши живо и цепляюще.

ТЕКСТ:
{content}
"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет 👋\n\n"
        "Я превращаю один кусок контента в посты для соцсетей.\n\n"
        "Просто пришли текст (статья, пост, сценарий, расшифровка) 👇"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text

    await update.message.reply_text("⏳ Генерирую контент, подожди пару секунд...")

    prompt = PROMPT_TEMPLATE.format(content=user_text)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    result = response.choices[0].message.content

    await update.message.reply_text(result)

def main():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()
