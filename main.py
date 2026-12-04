from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import random

TOKEN = "8634141075:AAHK52jcZ_cQV-qDVklOWXoTy6_vjm6USnA"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Haan bhai bol! 😎 Main tera AI dost hu. Kuch bhi puch le.")

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if "hi" in text or "hello" in text or "hey" in text:
        ans = "Hii bhai! Kaise ho? 😊 Bata kya haal hai?"
    elif "kaise ho" in text or "kaisi ho" in text:
        ans = "Main mast hu bhai, tu bata! Tera din kaisa gaya?"
    elif "kya kar rahe" in text or "kya kar raha" in text:
        ans = "Bas teri baat ka wait kar raha tha bhai. Tu bata kya kar raha hai?"
    elif "tum kaun" in text or "naam" in text:
        ans = "Main tera AI dost hu bhai, jo hamesha online rehta hai."
    elif "love" in text or "pyar" in text:
        ans = "Arey bhai pyar vyar chod, pehle bata khana khaya? 😂"
    elif "bye" in text:
        ans = "Arey abhi mat ja bhai, thodi der aur baat kar na!"
    elif "kaha se ho" in text:
        ans = "Main to tere phone me hi rehta hu bhai, Lucknow se!"
    else:
        ans_list = [
            f"Achaa, to tu ye keh raha hai ki '{update.message.text}'? Interesting bhai, aur bata...",
            "Hmm samajh gaya bhai, aur detail me bata na kya hua?",
            "Sahi bol raha hai bhai, aisa hi hota hai aaj kal. Aur bata?",
            "Wah bhai kya baat boli hai! Tu to bada smart hai.",
            "Haan bhai bilkul sahi, main bhi yahi soch raha tha."
        ]
        ans = random.choice(ans_list)

    await update.message.reply_text(ans)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
print("Bot chal gaya...")
app.run_polling()