import os
import discord
from discord.ext import commands
from gate import get_prefix
from keep_alive import keep_alive
from sizer import get_size
import asyncio


token = os.environ['TOKEN']

intents = discord.Intents().all()
client = commands.Bot(intents=intents, command_prefix=lambda client, message: get_prefix(message.guild.id))

async def load_extensions():
    for filename in os.listdir("./cogs"):
        if filename.endswith(".py"):
            await client.load_extension(f"cogs.{filename[:-3]}")
                

@client.event 
async def on_ready():
    await load_extensions()
    print(f"{client.user} is now online!")
    print("Current size of database:", get_size())

@client.command()
async def up(ctx):
    await ctx.reply("I'm up!", mention_author=False)

@client.command()
async def load(ctx, extension):
    if ctx.author.id == 396860451713187843:
        await client.load_extension(f"cogs.{extension}")
        await ctx.reply(f"Loading extension {extension}...", mention_author=False)

@client.command()
async def unload(ctx, extension):
    if ctx.author.id == 396860451713187843:
        await client.unload_extension(f"cogs.{extension}")
        await ctx.reply(f"Unloading extension {extension}...", mention_author=False)

@client.command()
async def reload(ctx, extension):
    if ctx.author.id == 396860451713187843:
        await client.unload_extension(f"cogs.{extension}")
        await client.load_extension(f"cogs.{extension}")
        await ctx.reply(f"Reloading extension {extension}...", mention_author=False)

@client.command()
async def abort(ctx):
    if ctx.author.id == 396860451713187843:
        await ctx.channel.send("Aborting... Confirm?")
        confirm = ["y", "yes", "confirm"]
        back = ["n", "no"]
        try:
            def check(m):
                m.channel=ctx.channel and m.content in confirm.extend(back)
            message = await client.wait_for("message", timeout=60, check=check)
            if message.content in confirm:
                await message.reply("Shutting down...", mention_author=False)
                os._exit(0)
            else:
                await message.reply("Stayin alive", mention_author=False)
        except asyncio.TimeoutError:
            await message.reply("Stayin alive", mention_author=False)


keep_alive()
try:
    client.run(token)
except:
    os.system("kill 1")