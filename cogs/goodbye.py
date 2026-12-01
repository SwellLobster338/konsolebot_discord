import json

import discord
import pymysql
from discord.ext import commands
from scripts import db, help


class goodbye(commands.Cog):
    def __init__(self,bot):
        self.bot = bot

    json_config_file = './db/config.json'
    global jsonconfig
    jsonconfig = {}
    with open(json_config_file, 'r') as file:
        jsonconfig = json.load(file)

    @commands.Cog.listener()
    async def on_member_remove(self, member):
        try:
            #now  = datetime.now()
            #time = now.strftime("%H:%M:%S")
            connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
            cursor = connect.cursor()
            cursor.execute(db.select_table("save_state", "state", "guild_id", member.guild.id))
            res = cursor.fetchone()
            if res is not None:
                user_roles = []
                for role in member.roles:
                    user_roles.append(role.id)
                user_roles.remove(member.guild.id) 
                user_roles = str(user_roles).replace('[','').replace(']','')
                cursor.execute(f"SELECT roles FROM save_roles WHERE guild_id = '{member.guild.id}' AND user_id = '{member.id}'")
                res = cursor.fetchone()
                if res == None:
                    val = (str(member.guild.id), str(member.id), str(user_roles))                 
                    cursor.execute("INSERT INTO save_roles (guild_id, user_id, roles) VALUES(%s, %s, %s)", val)  
                else:
                    cursor.execute(f"UPDATE save_roles SET roles = '{user_roles}' WHERE guild_id = '{member.guild.id}' AND user_id = '{member.id}'")
                connect.commit()
            cursor.execute(db.select_table("goodbye", "channel_id", "guild_id", member.guild.id))
            chan = cursor.fetchone()
            if chan is None:
                return
            cursor.execute(db.select_table("goodbye", "text", "guild_id", member.guild.id))
            desc = cursor.fetchone()
            desc = str(desc[0])
            if desc == "None": 
                desc = "{MEMBER} пока."
            gb = discord.Embed(title="Пользователь вышел", description=desc.format(MEMBER=member, MENTION=member.mention), color=0xf4211a)
            #gb.add_field(name="Время", value=time, inline=False)
            gb.set_author(name=f"{member.guild}", icon_url=f"{member.guild.icon_url}")
            channel = self.bot.get_channel(id=int(chan[0]))
            cursor.close()
            connect.close()  
            await channel.send(embed=gb)
        except Exception as e:
            print("Ошибка в member.remove")
            glogs = self.bot.get_channel(681471235028287491)
            await glogs.send(f"```{e}```")
            raise e

            


    @commands.group(invoke_without_command=True)
    async def goodbye(self, ctx):
        await ctx.send(help.goodbye)

    @goodbye.command()
    async def channel(self, ctx, channel: discord.TextChannel=None):
        try:
            author =  ctx.message.author     
            if author.guild_permissions.administrator: 
                connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = connect.cursor()
                cursor.execute(db.select_table("goodbye", "channel_id", "guild_id", ctx.guild.id))
                result = cursor.fetchone()
                if result is None:
                    val = (ctx.guild.id, channel.id)
                    cursor.execute(db.insert_table("goodbye","guild_id","channel_id"), val)
                else:
                    cursor.execute("UPDATE goodbye SET channel_id = '{}' WHERE guild_id = '{}'".format(channel.id, ctx.guild.id))
                connect.commit()
                cursor.close()
                connect.close()
                await ctx.send(f"bot: Каналом для прощальных сообщений был установлен {channel.mention}")
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Администратор**.")
        except:
            await ctx.send("bot: Неизвестная ошибка")

    @goodbye.command()
    async def clear(self, ctx):
        try:
            author =  ctx.message.author
            if author.guild_permissions.administrator:
                connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = connect.cursor()
                cursor.execute(db.select_table("goodbye", "channel_id", "guild_id", ctx.guild.id))
                result = cursor.fetchone()
                if result is None:
                    await ctx.send("bot: Запись для данного сервера не обнаружена. Делать больше нечего.")
                else:
                    cursor.execute(db.delete_table("goodbye", "guild_id", ctx.guild.id))
                    await ctx.send("bot: Запись для данного сервера была успешно очищена")  
                connect.commit()
                cursor.close()
                connect.close()  
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Администратор**.")
        except:
            await ctx.send("bot: Неизвестная ошибка")

    @goodbye.command(pass_context=True)
    async def text(self, ctx,*,content=None):
        try:
            author = ctx.message.author
            if author.guild_permissions.administrator:
                if content is None:
                    return await ctx.send("bot: Укажите текст для прощальных сообщений")
                connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = connect.cursor()
                cursor.execute(db.select_table("goodbye", "text", "guild_id", ctx.guild.id))
                res = cursor.fetchone()
                if res is None:
                    val = (ctx.guild.id, content)
                    cursor.execute(db.insert_table("goodbye","guild_id","text"), val)
                else:
                    cursor.execute("UPDATE goodbye SET text = '{}' WHERE guild_id = '{}'".format(content, ctx.guild.id))
                connect.commit()
                cursor.close()
                connect.close()
                await ctx.send(f"bot: Текст для прощальных сообщений был установлен") 
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Администратор**.")
        except:
            await ctx.send("bot: Ошибка в аргументе или недостаточно прав")


def setup(bot):
    bot.add_cog(goodbye(bot))
