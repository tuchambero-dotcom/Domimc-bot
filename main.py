from flask import Flask
import threading
app = Flask(__name__)
@app.route('/')
def home():
    return "Bot online!"
threading.Thread(target=lambda: app.run(host='0.0.0.0', port=10000)).start()import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot prendido como {bot.user}")

@bot.command()
async def ip(ctx):
    await ctx.send("🎮 **IP de Java** Domimc.xyz\n📦 **Versión:** 1.21+")
                        **IP de Bedrock** Play.domimc.xyz
bot.run(os.getenv("TOKEN"))
