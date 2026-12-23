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

TOKEN = os.environ.get("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    intro = "Assalam-o-Alaikum! 👋\n\nI'm **Legend Haider**. 🔥\nI Am Editor And Mooder.\n\nJoin My Channel For Pro DPz And Pro Version Of All Apps 👇"
    keyboard = [[InlineKeyboardButton("📢 Join WhatsApp Channel", url="https://whatsapp.com/channel/0029VbENb1xBfxoCM9TLdr0o")],[InlineKeyboardButton("💬 Chat with Owner Legend Haider", url="https://wa.me/923305209086")]]
    await update.message.reply_text(intro, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        user_text = update.message.text
        prompt = f"Tum Legend Haider ka bot ho. Roman Urdu me jawab do, short aur funny jawab do. User ka dost Moon hai, Moon user ka bhai hai, Moon haider ke jan ka tota ha, dono ek dusre ke sath bohot ache lagte hain. User ne kaha: {user_text}"
        url = f"https://text.pollinations.ai/{prompt}"
        r = requests.get(url, timeout=30)
        await update.message.reply_text(r.text)
    except Exception as e:
        print(f"AI ERROR: {e}")
        await update.message.reply_text("Bhai thora wait karo, dobara bhejo.")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))
    print("Bot chal raha hai...")
    app.run_polling()
if __name__ == "__main__":
    main()
