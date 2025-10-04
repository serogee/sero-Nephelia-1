from gate import get_prefix
import re
import discord
from varbs import color, bot_emoji, bot_name
from timeit import default_timer as t

class Flags:

    def __init__(self, flags):
        self.text = flags

    def has_flag(self, flag):
        try:
            return flag in self.text
        except TypeError:
            return None

    def input(self, input):
        try:
            return re.search(input, self.text)
        except TypeError:
            return None

        
class Context:

    def __init__(self, message, prefix, name, flags, command):
        self.command = command
        self.trigger = name
        self.prefix = prefix
        self.message = message
        self.guild = message.guild
        self.channel = message.channel
        self.send = message.channel.send
        self.delete = message.delete
        self.author = message.author
        self.flags = Flags(flags)

    async def reply(self, content=None, embed=None, mention_author=False):
        await self.message.reply(content, embed=embed, mention_author=mention_author)

    async def get_reference(self):
        try:
            return await self.channel.fetch_message(self.message.reference.message_id)
        except:
            return None

class Command:

    def __init__(self, traceback, aliases=[], flags={}, mention_as_prefix=False):
        self.traceback = traceback
        self.name = traceback.__name__
        self.description = traceback.__doc__
        self.aliases = aliases
        self.flag_modes = flags
        self.mention_as_prefix = mention_as_prefix

    def embed(self, client, prefix):
        embed = discord.Embed(
            title=f"═════════\nHelp: **{self.name}**\n\u200b",
            color=color
            )
        embed.set_author(name=bot_name, icon_url=client.user.avatar)
        embed.set_thumbnail(url=client.user.avatar)
        embed.set_footer(text=f"{bot_emoji} {prefix}{self.name} {bot_emoji}")
        embed.description = f"```\n - {self.description}\n```\u200b"
        if self.aliases:
            embed.add_field(name=f"__Aliases__", value=", ".join([f"`{prefix}{alias}`" for alias in self.aliases]), inline=False)
        for mode, flags in self.flag_modes.items():
            embed.add_field(name=f"__{mode}__", value="\n\n".join([f"= **{flag}**```\n{desc}\n```" for flag, desc in flags]), inline=False)
        return embed
        

    def __iter__(self):
        yield self.name
        for alias in self.aliases:
            yield alias

    def __contains__(self, item):
        return item in [self.name].extend(self.aliases)

class Group:

    def __init__(self, name, description):
        self.commands = []
        self.name = name
        self.descripion = description

    def __contains__(self, item):
        item = item.lower()
        for command in self:
            if item in command:
                return True
        return False

    def __iter__(self):
        yield from self.commands

    def command_names(self):
        for command in self.commands:
            yield command.name

class flagged_commands:

    groups = {}

    def __init__(self, group="Default", description="No description set"):
        self.client = None
        self.group = group
        self.instance_commands = []
        if self.group not in self.groups:
            self.groups[self.group] = Group(name=group, description=description)

    def command(self, aliases=[], flag_modes={}, mention_as_prefix=False):
        def decorator(func):
            command = Command(func, aliases, flag_modes, mention_as_prefix)
            self.groups[self.group].commands.append(command)
            self.instance_commands.append(command)
            return func
        return decorator

    async def process_command(self, message):
        mcont = message.content
        p = get_prefix(message.guild.id)
        mention = f"<@{self.client.user.id}>"
        prep = re.sub(r"([\W])", r"\\\1", p)

        for command in self.instance_commands:
            
            if command.mention_as_prefix:
                prep = rf"(?:{prep}|{mention}\ *)"
                
            for alias in command:
                rep = re.sub(r"([\W])", r"\\\1", alias)
                rep = re.sub(r"([a-zA-Z])", lambda pat: f"[{pat.group(1).lower()}{pat.group(1).upper()}]", rep)
                
                match = re.search(rf"^{prep}{rep}([^ \t\n\u200b]+)?(?:[ \t\n\u200b]+)?(.+)?", mcont, re.DOTALL)
                if match:
                    await command.traceback(Context(message, p, alias, match.group(1), command), match.group(2))
                    break
            
        
        