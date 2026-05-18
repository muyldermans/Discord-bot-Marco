import discord
from discord.ext import commands
from collections import defaultdict
from datetime import datetime
import os

# 🔑 token komt uit Render Environment Variables
TOKEN = os.getenv("TOKEN")

# 🟡 VERVANG DIT door je echte kanaal-ID
LIMITED_CHANNEL_ID = 1343001012553912371

DAILY_LIMIT = 5

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

user_message_counts = defaultdict(int)
current_day = datetime.utcnow().day


@bot.event
async def on_ready():
    print(f"Ingelogd als {bot.user}")


@bot.event
async def on_message(message):
    global current_day

    # ignore bots
    if message.author.bot:
        return

    # reset per dag
    now = datetime.utcnow()
    if now.day != current_day:
        user_message_counts.clear()
        current_day = now.day

    # alleen in specifiek kanaal
    if message.channel.id == LIMITED_CHANNEL_ID:
        user_id = message.author.id

        # limiet check
        if user_message_counts[user_id] >= DAILY_LIMIT:
            await message.delete()

            try:
                await message.author.send(
                    "Je mag maar 5 berichten per dag sturen in dit kanaal."
                )
            except:
                pass

            return

        user_message_counts[user_id] += 1

    await bot.process_commands(message)


bot.run(TOKEN)
