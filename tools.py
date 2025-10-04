from database import DB
from varbs import default_prefix
import re

db = DB("db/Servers")

def has_perms(author, gid):
    if author.guild_permissions.administrator:
        return True
    else:
        try:
            author_roles = [ar.id for ar in author.roles]
            for role in db[f"{gid}.json"]["Admins"]:
                if role in author_roles:
                    return True
        except KeyError:
            return False

def get_prefix(gid):
    key = f"{gid}.json"
    if key in db and "Prefix" in db[key]:
        return db[key]["Prefix"]
    return default_prefix

def undsify(text):
    return re.split(r"[ \t\n\u200b]*\$[ \t\n\u200b]*", text)