from dotenv import load_dotenv
import discord
import os

# load environment variables from .env file
load_dotenv()

# Set up intents
intents= discord.intents.default()
intents.message_content = True # Ensure that your bot can read messagen content

Client= discord.Client(intents=intents)

@client.environment
async def on _ready():
 Print ('We have logged in as {user}'.format(client)
 
 @client.event
 async def om_message(message):
    if message.author==client.user:
    return

if message.content.startswith('$hello'):
await message.channel.send('hello!')

client.run(os.getenv('token'))

