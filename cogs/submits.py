import json

import discord
import pymysql
from discord.ext import commands
from scripts import db, help


class submits(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    json_config_file = './db/config.json'
    global jsonconfig
    jsonconfig = {}
    with open(json_config_file, 'r') as file:
        jsonconfig = json.load(file)

    @commands.group(invoke_without_command=True)
    async def poll(self, ctx):
        await ctx.send(help.poll)

    @poll.command(pass_context=True)
    async def create(self, ctx, *, arg=None):
        try:
            author = ctx.message.author    
            if author.guild_permissions.manage_messages:
                if arg is None:
                    return await ctx.send("bot: Укажите текст")
                connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = connect.cursor()
                cursor.execute(db.select_table("submit", "channel_id", "guild_id", ctx.guild.id)) 
                chan = cursor.fetchone()
                if chan is None:
                    return await ctx.send("bot: На данном сервере не активирован канал для предложений")          
                else:
                    channel = self.bot.get_channel(id=int(chan[0]))
                    user = ctx.message.author
                    submit = discord.Embed(title=f"<:speech_balloon:644199603033473055> Предложение пользователя {user}", description=arg, color=0x00ff00)
                    msg = await channel.send(embed=submit)
                    emoj = self.bot.get_emoji(656155011687907358)
                    emoj2 = self.bot.get_emoji(656155011746889758)
                    await msg.add_reaction(emoj)
                    await msg.add_reaction(emoj2)
                connect.commit()
                cursor.close()
                connect.close()     
            else:
                await ctx.send("bot: Недостаточно прав для выполнения данной команды. Необходимые права: **Управление сообщениями**.")
        except:
            await ctx.send("bot: Ошибка в аргументе или недостаточно прав")

                     

    @poll.command(pass_context=True)
    async def channel(self, ctx, channel: discord.TextChannel=None):
        try:
            author = ctx.message.author
            if author.guild_permissions.administrator:
                connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = connect.cursor()
                cursor.execute(db.select_table("submit", "channel_id", "guild_id", ctx.guild.id))
                result = cursor.fetchone()
                if result is None:
                    val = (ctx.guild.id, channel.id)
                    cursor.execute(db.insert_table("submit","guild_id","channel_id"), val)
                else:
                    cursor.execute("UPDATE submit SET channel_id = '{}' WHERE guild_id = '{}'".format(channel.id, ctx.guild.id))
                connect.commit()
                cursor.close()
                connect.close()
                await ctx.send(f"bot: Каналом для предложений был установлен {channel.mention}")
            else:
                await ctx.send("bot: Недостаточно прав для выполнения данной команды. Необходимые права: **Администратор**.")
        except:
            await ctx.send("bot: Ошибка в аргументе или недостаточно прав")

    @poll.command(pass_context=True)
    async def clear(self, ctx):
        try:
            author = ctx.message.author
            if author.guild_permissions.administrator:
                connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = connect.cursor()
                cursor.execute(db.select_table("submit", "channel_id", "guild_id", ctx.guild.id))
                result = cursor.fetchone()
                if result is None:
                    await ctx.send("bot: Запись для данного сервера не обнаружена. Делать больше нечего.")
                else:
                    cursor.execute(db.delete_table("submit", "guild_id", ctx.guild.id))
                    await ctx.send("bot: Запись для данного сервера была успешно очищена")  
                connect.commit()
                cursor.close()
                connect.close()        
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Администратор**.")
        except:
            await ctx.send("bot: Неизвестная ошибка")

def setup(bot):
    bot.add_cog(submits(bot))
