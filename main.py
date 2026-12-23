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

import os
GROQ_KEY = os.environ.get("GROQ_KEY")

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        user_text = update.message.text
        headers = {"Authorization": f"Bearer {GROQ_KEY}", "Content-Type": "application/json"}
        data = {
            "model": "openai/gpt-oss-120b",
            "messages": [
                {"role": "system", "content": "Tum Haider AI Bot ho. Tumhara owner, creator aur malik sirf Legend Haider hai. Moon Legend Haider ka dost hai, bhai jaisa hai, lekin Moon owner nahi hai. Mastani Legend Haider ki wife hai, uski pyari shahzadi hai, uski jaan hai. IMPORTANT RULE: Moon aur Mastani ka naam sirf tab lena jab user khud unke bare me puche ya unki baat kare. Har jawab me unka naam mat ghusana. Normal baat me sirf usi sawal ka jawab do. Hamesha Roman Urdu me jawab do."},
                {"role": "user", "content": user_text}
            ]
        }
        r = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, json=data, timeout=30)
        print("GROQ REPLY:", r.text[:500])
        reply = r.json()["choices"][0]["message"]["content"]
        await update.message.reply_text(reply)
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
