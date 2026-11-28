import discord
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
    await ctx.send("🎮 **IP de DomiMC:** domimc.play.com\n📦 **Versión:** 1.20+")

bot.run(os.getenv("TOKEN"))
