
import os
import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

TOKEN = os.getenv("BOT_TOKEN")

MENU = ReplyKeyboardMarkup(
    [
        ["⚽ Analyser un match"],
        ["📊 Marchés disponibles"],
        ["ℹ️ Aide"]
    ],
    resize_keyboard=True
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "⚽ BIENVENUE SUR PRONOSTICS IA FOOTBALL !\n\n"
        "Ton assistant d'analyse de matchs de football.\n\n"
        "Je peux t'aider à étudier les statistiques, "
        "la forme des équipes et les différents marchés.\n\n"
        "Choisis une option dans le menu."
    )
    await update.message.reply_text(message, reply_markup=MENU)


async def aide(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "📖 GUIDE D'UTILISATION\n\n"
        "/start : Accueil\n"
        "/analyse : Analyser un match\n"
        "/aide : Afficher cette aide\n\n"
        "Les analyses doivent reposer sur des données "
        "réelles et vérifiables."
    )
    await update.message.reply_text(message, reply_markup=MENU)


async def analyse(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "⚽ ANALYSE DE MATCH\n\n"
        "Envoie les informations du match sous cette forme :\n\n"
        "Équipe domicile :\n"
        "Équipe extérieure :\n"
        "Championnat :\n"
        "Date du match :\n"
        "Cotes disponibles (facultatif) :\n\n"
        "Nous pourrons ensuite examiner les données "
        "nécessaires à une analyse sérieuse."
    )
    await update.message.reply_text(message, reply_markup=MENU)


async def messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texte = update.message.text

    if texte == "⚽ Analyser un match":
        await analyse(update, context)

    elif texte == "📊 Marchés disponibles":
        await update.message.reply_text(
            "📊 MARCHÉS DE PARIS\n\n"
            "1. 1N2\n"
            "2. Double chance\n"
            "3. Plus ou moins de buts\n"
            "4. Les deux équipes marquent\n"
            "5. Score exact\n"
            "6. Mi-temps / Fin de match\n\n"
            "Le marché pertinent devra être choisi "
            "selon les statistiques disponibles."
        )

    elif texte == "ℹ️ Aide":
        await aide(update, context)

    else:
        await update.message.reply_text(
            "✅ Informations reçues !\n\n"
            "Cette version de base ne dispose pas encore "
            "d'une connexion aux statistiques sportives "
            "ni au moteur d'intelligence artificielle.\n\n"
            "Les données devront être vérifiées avant "
            "de produire un pronostic."
        )


def main():
    if not TOKEN:
        raise RuntimeError("La variable BOT_TOKEN est absente.")

    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("aide", aide))
    application.add_handler(CommandHandler("analyse", analyse))
    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, messages)
    )

    print("Pronostics IA Football est en ligne !")
    application.run_polling()


if __name__ == "__main__":
    main()

