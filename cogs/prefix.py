from discord.ext import commands
from database import DB
from varbs import default_prefix
from tools import has_perms
from alt_commands import flagged_commands

db = DB("db/Servers")
flagged = flagged_commands("Settings")

def set_prefix(gid, new=None):
    key = f"{gid}.json"
    if key in db:
        db_load = db[key]
        if new is None:
            del db_load["Prefix"]
            if db_load == {}:
                del db[key]
            else:
                db[key] = db_load
        else:
            db_load["Prefix"] = new
            db[key] = db_load
    elif key not in db:
        if new is None:
            return
        else:
            db[key] = {
                "Prefix": new
            }

@flagged.command(mention_as_prefix=True)
async def prefix(context, new_prefix):
    """Changes my prefix for this server"""
    p = context.prefix
    cgid = context.guild.id
    if not new_prefix:
        if flagged.client.user.mentioned_in(context.message):
            await context.send(f"My current prefix for this server is `{p}`")
        else:
            await context.send(embed=context.command.embed(flagged.client, p))
    elif has_perms(context.author, cgid):
        if new_prefix == default_prefix:
            edit_text = f"My prefix for this server has been set to the default, `{new_prefix}`."
            new_prefix = None
        else:
            edit_text = f"My prefix for this server has been set to `{new_prefix}`"
        set_prefix(cgid, new_prefix)
        await context.send(edit_text)
    else:
        context.reply("You do not have permission to change my prefix!")
        

class Prefix(commands.Cog):

    def __init__(self, client):
        self.client = client
        flagged.client = client

    @commands.Cog.listener()
    async def on_message(self, message):
        await flagged.process_command(message)

          
async def setup(client):
    await client.add_cog(Prefix(client))