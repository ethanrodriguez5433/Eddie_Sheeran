import json
import discord
from discord.ext import commands


#Load Discord Bot token from config file
with open("config.json") as f:
    config = json.load(f)
TOKEN = config["TOKEN"]


intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True

Eddie = commands.Bot(command_prefix='::', intents=intents)



@Eddie.command()
async def eddie(ctx):
    if ctx.author.voice:
        channel = ctx.author.voice.channel
        await channel.connect()
        await ctx.send(f'Joined {channel.name}')
    else:
        await ctx.send("You are not in a channel")

@Eddie.command()
async def leave(ctx):
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send('Disconnected')
    else:
        await ctx.send("I'm not in a voice channel :(")


Eddie.run(TOKEN)
