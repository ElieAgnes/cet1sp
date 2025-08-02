#Discord library
import discord # type: ignore
from discord.ext import commands # type: ignore

#Erreurs et logs
import sys

from dotenv import load_dotenv # type: ignore
import os

import logging

class Bot(commands.Bot):
    channel_source = None
    channel_cible = None

    def __init__(self, intents: discord.Intents) -> None:
        super().__init__(command_prefix="!", intents=intents)
        
    async def setup_hook(self) -> None:
        await self.tree.sync()

    async def on_ready(self) -> None: 
        print("Ready!")
        game = discord.Game("à scanner un channel")
        await self.change_presence(activity=game)
        self.channel_source = int(os.getenv('CHANNEL_SOURCE'))
        self.channel_cible = int(os.getenv('CHANNEL_CIBLE'))

    async def on_message(self, message) -> None:
        if message.channel.id == self.channel_source and message.author != self:
            print("Message received")

            if message.attachments != []:
                print("File found")
                channel = bot.get_channel(self.channel_cible)

                for files in message.attachments:
                    img = await files.to_file()
                    img.filename = 'image.png'
                    embed = discord.Embed()
                    embed.set_image(url='attachment://image.png')

                    await channel.send(content="Envoyé par " + message.author.global_name + ":" + message.content, file=img, embed=embed)
                    await message.channel.send(content="Proposition envoyée")
                
                await message.delete()
            elif 'https://' in message.content or 'http://' in message.content:
                await message.delete()
                await message.channel.send(content="Pas de lien ici, si tu veux faire une proposition upload la/les image(s)")




sys.stdout = sys.stderr

intents = discord.Intents.default()
intents.message_content = True
bot = Bot(intents=intents)

load_dotenv()
BOT_KEY = os.getenv('BOT_KEY')
bot.run(BOT_KEY)