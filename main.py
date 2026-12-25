
import discord
from discord.ext import commands
from collections import defaultdict
from datetime import datetime
from zoneinfo import ZoneInfo
import os

TOKEN = os.getenv("TOKEN")

LIMITED_CHANNEL_ID = 1343001012553912371
DAILY_LIMIT = 4

if not TOKEN:
    raise RuntimeError("TOKEN ontbreekt in Render!")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

user_message_counts = defaultdict(int)
current_day = datetime.now(ZoneInfo("Europe/Brussels")).date()


@bot.event
async def on_ready():
    print(f"Ingelogd als {bot.user}")


@bot.event
async def on_message(message):
    global current_day

    if message.author.bot:
        return

    today = datetime.now(ZoneInfo("Europe/Brussels")).date()

    if today != current_day:
        user_message_counts.clear()
        current_day = today

    if message.channel.id == LIMITED_CHANNEL_ID:
        user_id = message.author.id

        if user_message_counts[user_id] >= DAILY_LIMIT:
            try:
                await message.delete()
            except discord.Forbidden:
                print("Geen toestemming om berichten te verwijderen.")

            try:
                await message.author.send(
                    "Je mag maar 4 liedjes aanvragen per uitzending van NumberOne!"
                )
            except discord.Forbidden:
                pass

            return

        user_message_counts[user_id] += 1

    await bot.process_commands(message)


TOKEN = os.getenv("TOKEN")

if not TOKEN:
    raise RuntimeError("TOKEN ontbreekt!")

bot.run(TOKEN)
