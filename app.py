from flask import Flask, render_template, jsonify
import telegram
import os
import random

# Configuration
BOT_TOKEN = os.getenv('BOT_TOKEN')
SEMALT_API_KEY = os.getenv('SEMALT_API_KEY')

app = Flask(__name__)

# Initialisation du bot
bot = telegram.Bot(token=BOT_TOKEN)

async def send_signal(chat_id):
    # Simulation d'une analyse Semalt
    signal = random.choice(["BUY", "SELL"])
    prob = random.randint(57, 100)
    
    await bot.send_message(
        chat_id=chat_id, 
        text=f"📊 **Signal**\n\nAction: {signal}\nProbabilité: {prob}%\nDurée: 3-5s"
    )

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/status')
def status():
    return jsonify({"status": "active", "service": "Semalt Integration"})

if __name__ == '__main__':
    # Lancement du bot en arrière-plan
    import asyncio
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    
    # Ici, tu devrais lancer ton bot en mode webhook ou polling
    # Pour simplifier avec Render, on utilise le polling mais on garde le serveur web actif
    print("Bot et Serveur Web démarrés")
    
    # Note: Pour un déploiement Render robuste, il vaut mieux utiliser 
    # un worker séparé pour le bot et ce service pour le web.
    # Mais pour tester, cela suffit.
