import os
import threading
from flask import Flask
import discord
from discord.ext import commands

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot online!"

def run_web():
    app.run(host='0.0.0.0', port=10000)

threading.Thread(target=run_web).start()

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Conectado como {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong! Estoy online ✅")

@bot.command()
async def ip(ctx):
    await ctx.send("La IP del server es: Domimc.xyz | Bedrock: Play.domimc.xyz")

TOKEN = os.getenv("DISCORD_TOKEN")
bot.run(TOKEN)
