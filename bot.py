import os
from google import genai
from google.genai import types
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes

TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
client = genai.Client(api_key="8503509151:AAHP07LSP5q3DXJiX2KlwaILHF5bE13AMuc"

histories = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("مرحبا! أنا IntelligentTrandBot، كيف نخدمك؟")

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    history = histories.setdefault(uid, [])
    history.append(types.Content(role="user", parts=[types.Part(text=update.message.text)]))

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=history[-20:],
        config=types.GenerateContentConfig(
            system_instruction="أنت مساعد ذكي ومفيد. جاوب بنفس لغة المستخدم.",
            max_output_tokens=1000,
        ),
    )
    reply = response.text or "ما قدرتش نجاوب، عاود المحاولة."
    history.append(types.Content(role="model", parts=[types.Part(text=reply)]))
    await update.message.reply_text(reply)

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))
app.run_polling()
