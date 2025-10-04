import discord

default_prefix = "&"
color = 0x0e8bf3
bot_name = "Nephelia"
bot_emoji = "💠"
mudae = 432610292342587392

def default_embed(client, prefix, name):
    embed = discord.Embed(
        title=f"═════════\nHelp: **{name}**\n\u200b",
        color=color
        )
    embed.set_author(name=bot_name, icon_url=client.user.avatar)
    embed.set_thumbnail(url=client.user.avatar)
    embed.set_footer(text=f"{bot_emoji} {prefix}{name} {bot_emoji}")
    return embed
    

def prefix_embed(prefix, client):
    embed = discord.Embed(
        title="═════════\n**Help: __prefix__**\n═════════",
        description="```\n- Changes my prefix for this server\n```",
        color=color
        )
    embed.set_author(name=bot_name, icon_url=client.user.avatar)
    embed.set_thumbnail(url=client.user.avatar)
    embed.set_footer(text=f"{bot_emoji} {prefix}prefix {bot_emoji}")
    return embed
    
def dsify_embed(prefix, client):
    mypfp = client.user.avatar
    embed = discord.Embed(
        title="═════════\n**Help: __dsify__**\n═════════",
        description="- Converts copied list from mudae into a usable format with `$` at the end of each item\n\u200b",
        color=color
    )
    embed.set_author(name=bot_name, icon_url=mypfp)
    embed.set_thumbnail(url=mypfp)
    embed.add_field(name="__Primary Flags (Modes)__", value="\
                    **\u200b= r**\
                    \nAdds `$` in between items. Use with `v` flag in a Mudae list. (ie. `$mmv`, `$fnv`)\
                    \n \
                    \n**\u200b= a**\
                    \nFixes and adds `$` in between itemsfor Mudae lists with flags `a` and `b`. (ie. `$mmab`, `$fnab`)\
                    \n \
                    \n**\u200b= l**\
                    \nFixes and adds `$` in between items for `$llanim` and `$llgame`.\
                    \n \
                    \n**\u200b= p**\
                    \nFixes and adds `$` in between items in `$mpd` and `$mpdo` for pin trading. \
                    \n\u200b", inline=False)
    embed.add_field(name="__Optional Flags__", value=f"\
                    **\u200b= c** \
                    \nCompacts everything instead of creating new lines.\
                    \n \
                    \n**\u200b= e** \
                    \nCompact without spaces (overrides the c flag) \
                    \n \
                    \n**\u200b= x** \
                    \nAdds `--` to the start of every item\
                    \n \
                    \n**\u200b= d** \
                    \nDeletes command.\
                    \n \
                    \n**\u200b= dd** \
                    \nDeletes command and adds an option to delete my reply.\
                    \n \
                    \n**\u200b= w** \
                    \nAllows you to send multiple messages to be converted. When you use this flag, send `{prefix}` when you are finished sending all the text.\
                    \n \
                    \n**\u200b= $`[Mudae Command]`** \
                    \nI'll add this to the start of the text, to make it easier for you to copy paste\
                    \n\u200b", inline=False)
    embed.add_field(name="__Filter Flags (For series list mode)__", value="\
                    **\u200b= t>`[Min Total]`** \
                    \nMinimum total characters in each series. Used with the flag `a`.\
                    \n \
                    \n**\u200b= t<`[Max Total]`** \
                    \nMaximum total characters in each series. Used with the flag `a`.\
                    \n \
                    \n**\u200b= o>`[Min Owned]`** \
                    \nMinimum owned characters in each series. Used with the flag `a`.\
                    \n \
                    \n**\u200b= o<`[Max Owned]`** \
                    \nMaximum owned characters in each series. Used with the flag `a`.\
                    \n\u200b", inline=False)
    embed.add_field(name="__Examples__", value=f"```\
                    \n{prefix}dsifyr [List from $llv]\
                    \n``` ```\
                    \n{prefix}dsifysd [List from $wlab]\
                    \n``` ```\
                    \n{prefix}dsifypc [List from $mpdo @other_user]\
                    \n```", inline=False)
    embed.set_footer(text= f"{bot_emoji} {prefix}dsify {bot_emoji}" )
    return embed