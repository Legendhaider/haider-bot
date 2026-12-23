import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is Live!")

def run_server():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()

threading.Thread(target=run_server, daemon=True).start()

from google import genai
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "9193565428:AAEVCA8V0OtMM_PNWw-2oJCv0Q-jWIauRAI"
GEMINI_KEY = "AQ.Ab8RN6Ls-tfQwUG_IBsz2DYs0O4UnWdzt-f3rBJnFesvJm-2mg"

client = genai.Client(api_key=GEMINI_KEY)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    intro = (
        "Assalam-o-Alaikum! 👋\n\n"
        "I'm **Legend Haider**. 🔥\n"
        "I Am Editor And Modder.\n\n"
        "Join My Channel For Pro DPz And Pro Version Of All Apps 👇"
    )
    keyboard = [
        [InlineKeyboardButton("📢 Join WhatsApp Channel", url="https://whatsapp.com/channel/0029VbENb1xBfxoCM9TLdr0o")],
        [InlineKeyboardButton("💬 Chat with Owner Legend Haider", url="https://wa.me/923305209086")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(intro, reply_markup=reply_markup, parse_mode="Markdown")

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=update.message.text
        )
        await update.message.reply_text(response.text)
    except Exception as e:
        print(f"GEMINI ERROR: {e}")
        await update.message.reply_text("Bhai thora wait karo, AI busy hai, dobara bhejo.")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))
    print("Bot chal raha hai...")
    app.run_polling()

if __name__ == "__main__":
    main()
