import os
import discord
from discord.ext import commands
import asyncio

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="/", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")
    await bot.tree.sync()

async def load_extensions():
    for filename in os.listdir("cogs"):
        if filename.endswith(".py") and not filename.startswith("_"):
            extension = f"cogs.{filename[:-3]}"
            try:
                if extension in bot.extensions:
                    await bot.reload_extension(extension)
                else:
                    await bot.load_extension(extension)
            except Exception as e:
                print(f"Error loading {filename}: {e}")

async def main():
    await load_extensions()
    await bot.start("TOKEN_HERE")

asyncio.run(main())
