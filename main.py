import os, threading, requests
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

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("9193565428:AAGfWdSM68nr1m6R-Juzkzt5uGWggZ990f0")
GEMINI_KEY = os.environ.get("AQ.Ab8RN6I9E8IMO1XMo23-uPBIJr-Vv9Ii_WbY7YO2PVs8XAkADQ")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    intro = "Assalam-o-Alaikum! 👋\n\nI'm **Legend Haider**. 🔥\nI Am Editor And Mooder.\n\nJoin My Channel For Pro DPz And Pro Version Of All Apps 👇"
    keyboard = [[InlineKeyboardButton("📢 Join WhatsApp Channel", url="https://whatsapp.com/channel/0029VbENb1xBfxoCM9TLdr0o")],[InlineKeyboardButton("💬 Chat with Owner Legend Haider", url="https://wa.me/923305209086")]]
    await update.message.reply_text(intro, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"
        headers = {"x-goog-api-key": GEMINI_KEY, "Content-Type": "application/json"}
        data = {"contents": [{"parts": [{"text": update.message.text}]}]}
        r = requests.post(url, headers=headers, json=data, timeout=30)
        reply = r.json()["candidates"][0]["content"]["parts"][0]["text"]
        await update.message.reply_text(reply)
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
