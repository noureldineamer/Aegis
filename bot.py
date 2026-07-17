import discord
import os
from dotenv import load_dotenv

load_dotenv()
bot_token = os.getenv("BOT_TOKEN")
user_id = int(os.getenv('USER_ID'))
channel_id = int(os.getenv('CHANNEL_ID'))

intents = discord.Intents.default()
intents.guilds = True
intents.messages = True
intents.message_content = True 
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    for guild in client.guilds:
        channel = guild.get_channel(channel_id)
        "user = await guild.fetch_member(user_id)"
        print(f"{guild.name}, {guild.id}: {channel.name}")
        await channel.send("sup this is a test message from amer's bot")

client.run(bot_token)
