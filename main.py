# ORACLE Telegram Bot – Starter seguro (PTB v20+)
import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

BOT_NAME = "Oracle AI"

# Carga variables desde .env (en el servidor o Codespaces)
load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
ORACLE_CHAT_ID = os.getenv("ORACLE_CHAT_ID", "")  # opcional (canal o chat)

# --- Handlers ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(f"{BOT_NAME} está en línea 🚀  Usa /help")

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "/start – Verificar estado\n"
        "/ping – Respuesta rápida\n"
        "/about – Info del sistema"
    )

async def ping(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("pong ✅")

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Oracle AI • Bot de notificaciones y reportes.")

# Mensaje automático al arrancar (opcional)
async def on_startup(app):
    if ORACLE_CHAT_ID:
        try:
            await app.bot.send_message(chat_id=ORACLE_CHAT_ID, text="🔮 Oracle AI bot iniciado.")
        except Exception as e:
            print(f"[STARTUP-NOTIFY][ERROR] {e}")

def main() -> None:
    if not TOKEN:
        raise RuntimeError("Falta TELEGRAM_BOT_TOKEN en variables de entorno (.env o servidor).")

    app = ApplicationBuilder().token(TOKEN).post_init(on_startup).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("ping", ping))
    app.add_handler(CommandHandler("about", about))

    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
