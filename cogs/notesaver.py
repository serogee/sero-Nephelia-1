import discord
from discord.ext import commands
from alt_commands import flagged_commands
from database import db
from tools import undsify
import asyncio

flagged = flagged_commands("NoteSaver")

def get_key(message, flags, switch_guild=True):

    if not flags.text:
        sgid = str(message.guild.id)
        ins = 1

    else:
        match = flags.input(r"(?:\d{18})?\.([1-4gs])")
        if match:
            ins = match.group(1)
            if ins == "g":
                return "Global_c"
            elif ins == "s":
                return "Global_s"
        else:
            ins = "1"
            
        if switch_guild:
            match = flags.input(r"\.(\d{18})")
            if match:
                sgid = match.group(1)
            else:
                sgid = str(message.guild.id)
        else:
            sgid = str(message.guild.id)

    return f"{sgid}ins{ins}"
        

@flagged.command(aliases=["n"])
async def note(context, content):
    """Command for setting notes manually. Designed to work mostly like Mudae `$note` command"""
    flags = context.flags
    auth = context.author
    ftext = flags.text
    key = get_key(context, flags)
    user = db(auth, key)
    
    if ftext:

        if "rall" in ftext or "removeall" in ftext:
            
            cancel = ["no", "n", "cancel"]
            confirm = ["yes","y", "confirm"]
            await context.reply("ALL your notes for THIS SERVER will be cleaned... Confirm?")
            try:
                resp = await client.wait_for("message", timeout=60, check=lambda m: m.author == context.author and m.content.lower() in confirm + cancel)
                if resp.content in confirm:
                    user.delete()
                    await context.message.add_reaction("☑️")
                else:
                    await context.send("How indecisive...")
            except asyncio.TimeoutError:
                await context.send("I guess you left already...")
            return

    if content is None:
        await context.send(embed=context.command.embed(client, context.prefix))

    else:
        arguments = undsify(content)

        note = arguments.pop(-1)
        exact = not flags.has_flag("q!")
        notenote = flags.has_flag("n")
            

        if notenote:
            if exact:
                user.delete(check=lambda i, n:)
            
                
        

@flagged.command(aliases=["mn", "mynote"])
async def mynotes(context, content):
    flags = context.flags
    csend = context.send

    try:
        auth = context.author
        key = get_key(context, flags)
        user = db(auth, key)

        exact = flags.has_flag("q=")
        item_search = flags.has_flag("p")
        
        
        
    except KeyError:
        await csend("You do not have notes for this server!")

class NoteSaver(commands.Cog):

    def __init__(self, myclient):
        self.client = myclient
        flagged.client = myclient
        global client
        client = myclient

    @commands.Cog.listener()
    async def on_message(self, message):
        await flagged.process_command(message)


          
async def setup(client):
    await client.add_cog(NoteSaver(client))