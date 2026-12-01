import json

import discord
import pymysql
from discord.ext import commands
from scripts import db


class autorole(commands.Cog):
    def __init__(self,bot):
        self.bot = bot

    json_config_file = './db/config.json'
    global jsonconfig
    jsonconfig = {}
    with open(json_config_file, 'r') as file:
        jsonconfig = json.load(file)


    @commands.group(invoke_without_command=True)
    async def autorole(self, ctx,*, role: discord.Role):
        try:
            author = ctx.message.author
            if author.guild_permissions.administrator:
                    connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                    cursor = connect.cursor()
                    cursor.execute(db.select_table("autoroles", "role_id", "guild_id", ctx.guild.id))
                    res = cursor.fetchone()
                    if res is None:
                        val = (ctx.guild.id, role.id)
                        cursor.execute(db.insert_table("autoroles","guild_id","role_id"), val)
                    else:
                        cursor.execute("UPDATE autoroles SET role_id = '{}' WHERE guild_id = '{}'".format(role.id, ctx.guild.id))
                    connect.commit()
                    cursor.close()
                    connect.close()
                    await ctx.send(f"bot: Автороль была установлена ``{role.name}``")
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Администратор**.")
        except:
            await ctx.send("bot: Ошибка в аргументе или недостаточно прав")

    @autorole.command(pass_context=True)
    async def clear(self, ctx):
        try:
            author = ctx.message.author
            if author.guild_permissions.administrator:
                connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = connect.cursor()
                cursor.execute(db.select_table("autoroles", "role_id", "guild_id", ctx.guild.id))
                res = cursor.fetchone()
                if res is None:
                    await ctx.send("bot: Запись для данного сервера не обнаружена. Делать больше нечего.")
                else:
                    cursor.execute(db.delete_table("autoroles", "guild_id", ctx.guild.id))
                    await ctx.send("bot: Автороль отключена. Запись для данного сервера была успешно очищена.")
                connect.commit()
                cursor.close()
                connect.close()
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Администратор**.")
        except:
            await ctx.send("bot: Неизвестная ошибка")

def setup(bot):
    bot.add_cog(autorole(bot))
