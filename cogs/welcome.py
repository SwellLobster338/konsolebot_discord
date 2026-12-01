import json

import discord
import pymysql
from discord.ext import commands
from scripts import db, help


class welcome(commands.Cog):
    def __init__(self,bot):
        self.bot = bot

    json_config_file = './db/config.json'
    global jsonconfig
    jsonconfig = {}
    with open(json_config_file, 'r') as file:
        jsonconfig = json.load(file)
    
    @commands.Cog.listener()
    async def on_member_join(self, member):
        try:
            connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
            cursor = connect.cursor()
            cursor.execute(db.select_table("save_state", "state", "guild_id", member.guild.id))
            res = cursor.fetchone()
            if res is not None:
                cursor.execute(f"SELECT roles FROM save_roles WHERE guild_id = '{member.guild.id}' AND user_id = '{member.id}'")
                res = cursor.fetchone()
                if res is not None:    
                    res = str(res[0]).split(",")
                    for role in res:
                        await member.add_roles(discord.utils.get(member.guild.roles, id=int(role)))
            cursor.execute(db.select_table("welcome", "channel_id", "guild_id", member.guild.id))
            chan = cursor.fetchone()
            if chan is None:
                return
            cursor.execute(db.select_table("welcome", "text", "guild_id", member.guild.id))
            desc = cursor.fetchone()
            desc = str(desc[0])
            if desc == "None":
                desc = "{MEMBER} привет."
            hello = discord.Embed(title="Приветствуем нового пользователя", description=desc.format(MEMBER=member, MENTION=member.mention), color=0x00ff00)
            hello.set_author(name=f"{member.guild}", icon_url=f"{member.guild.icon_url}")
            channel = self.bot.get_channel(id=int(chan[0]))
            await channel.send(embed=hello)
            cursor.execute(db.select_table("autoroles", "role_id", "guild_id", member.guild.id))
            result = cursor.fetchone()    
            if result is not None:
                role = discord.utils.get(member.guild.roles, id=int(result[0]))
                await member.add_roles(role, reason="Autorole")
            cursor.close()
            connect.close()
        except:
            pass


        
    @commands.group(invoke_without_command=True)
    async def welcome(self, ctx):
        await ctx.send(help.welcome)

    @welcome.command(pass_context=True)
    async def channel(self, ctx, chan: discord.TextChannel=None):
        try:
            author = ctx.message.author     
            if author.guild_permissions.administrator:
                connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = connect.cursor() 
                cursor.execute(db.select_table("welcome", "channel_id", "guild_id", ctx.guild.id))
                res = cursor.fetchone()
                if res is None:
                    val = (ctx.guild.id, chan.id)
                    cursor.execute(db.insert_table("welcome","guild_id","channel_id"), val)
                else:
                    cursor.execute("UPDATE welcome SET channel_id = '{}' WHERE guild_id = '{}'".format(chan.id, ctx.guild.id))  
                connect.commit()
                cursor.close()
                connect.close()
                await ctx.send(f"bot: Каналом для приветственных сообщений был установлен {chan.mention}")  
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Администратор**.")  
        except:
            await ctx.send("bot: Ошибка в аргументе или недостаточно прав")    


    @welcome.command(pass_context=True)
    async def clear(self, ctx):
        try:
            author = ctx.message.author
            if author.guild_permissions.administrator:
                connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = connect.cursor()
                cursor.execute(db.select_table("welcome", "channel_id", "guild_id", ctx.guild.id))
                res = cursor.fetchone()
                if res is None:
                    await ctx.send("bot: Запись для данного сервера не обнаружена. Делать больше нечего.")
                else:
                    cursor.execute(db.delete_table("welcome", "guild_id", ctx.guild.id))
                    await ctx.send("bot: Запись для данного сервера была успешно очищена")
                connect.commit()
                cursor.close()
                connect.close()
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Администратор**.")
        except:
            await ctx.send("bot: Неизвестная ошибка")
    
    @welcome.command(pass_context=True)
    async def text(self, ctx,*,content=None):
        try:    
            author = ctx.message.author
            if author.guild_permissions.administrator:
                if content is None:
                    return await ctx.send("bot: Укажите текст для приветственных сообщений")
                connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = connect.cursor()
                cursor.execute(db.select_table("welcome", "text", "guild_id", ctx.guild.id))
                res = cursor.fetchone()
                if res is None:
                    val = (ctx.guild.id, content)
                    cursor.execute(db.insert_table("welcome","guild_id","text"), val)
                else:
                    cursor.execute("UPDATE welcome SET text = '{}' WHERE guild_id = '{}'".format(content, ctx.guild.id))    
                connect.commit()
                cursor.close()
                connect.close()
                await ctx.send(f"bot: Текст для приветственных сообщений был установлен") 
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Администратор**.")
        except:
            await ctx.send("bot: Ошибка в аргументе или недостаточно прав")




       
def setup(bot):
    bot.add_cog(welcome(bot))
