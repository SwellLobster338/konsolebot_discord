import asyncio

import json
import time
import pymysql
import discord
from scripts import db
from discord.ext import commands


class mod(commands.Cog):
    def __init__(self,bot):
        self.bot = bot

    json_config_file = './db/config.json'
    global jsonconfig 
    jsonconfig = {}
    with open(json_config_file, 'r') as file:
        jsonconfig = json.load(file)

    @commands.command(pass_context=True)
    async def userdel(self, ctx, member:discord.Member=None,*, reason="Причина не указана"): # userdel - кик пользователя
        try:
            author = ctx.message.author
            if author.guild_permissions.kick_members:
                if member is None:
                    return await ctx.send("bot: Укажите пользователя") 
                if member is author:
                    return await ctx.send("bot: Вы не можете кикнуть самого себя")
                if member.guild_permissions.administrator:
                    return await ctx.send("bot: Кик администратора запрещён") 
                await member.kick(reason=reason)
                await ctx.send(f"bot: Пользователь был кикнут по причине: {reason}")
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Кикать участников**.")
        except:
            await ctx.send("bot: Ошибка в аргументе или недостаточно прав")

    @commands.command(pass_context=True)
    async def userban(self, ctx, member:discord.Member=None,*, reason="Причина не указана"): # devnull - бан пользователя
        try:
            author = ctx.message.author
            if author.guild_permissions.ban_members:          
                if member is None:
                    return await ctx.send("bot: Укажите пользователя")
                if member is author:
                    return await ctx.send("bot: Вы не можете забанить самого себя")
                if member.guild_permissions.administrator:
                    return await ctx.send("bot: Бан администратора запрещён")
                await member.ban(reason=reason)
                await ctx.send(f"bot: Пользователь был забанен по причине: {reason}")
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Банить участников**.")
        except:
            await ctx.send("bot: Ошибка в аргументе или недостаточно прав")
    
    @commands.group(invoke_without_command=True)
    async def clear(self, ctx,*,number:int=None): # clear - Очистка сообщений
        try:
            author = ctx.message.author
            if author.guild_permissions.manage_messages:
                if number <= 0:
                    return await ctx.send("bot: Укажите количество сообщений от одного")
                elif number > 1000:
                    return await ctx.send("bot: Вы не можете очистить более 1000 сообщений")
                else:
                    number = number + 1
                    await ctx.channel.purge(limit=number)
                    msg = await ctx.send(f"bot: Сообщения были очищены")
                    await asyncio.sleep(2)
                    await discord.Message.delete(msg)
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Управление сообщениями**.")
        except:
            await ctx.send("bot: Отсутствует аргумент или недостаточно прав")
    
    @clear.command(pass_context=True) 
    async def user(self,ctx,member=None,*, amount:int=None):
        try:
            author = ctx.message.author
            if author.guild_permissions.manage_messages:           
                if member is None or amount is None:                                
                    return await ctx.send("bot: Укажите пользователя и количество сообщений")                                                                                
                user = await commands.MemberConverter().convert(ctx, member)  
                await ctx.message.delete()                                                                     
                await ctx.channel.purge(limit=amount, check=lambda m: m.author == user)                                                                                                                                                                                                       
                successmessage = await ctx.send(f"bot: Сообщения пользователя {user.mention} очищены")    
                await asyncio.sleep(2)          
                await successmessage.delete() 
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Управление сообщениями**.")

                await ctx.send("bot: Отсутствует аргумент или недостаточно прав")
        except:
            await ctx.send("bot: Отсутствует аргумент или недостаточно прав")


    async def tempmute(self,member, minutes,reason):
        #try:
            role = discord.utils.get(member.guild.roles, name="Muted")
            await member.add_roles(role)
            connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
            cursor = connect.cursor()
            cursor.execute(f"SELECT * FROM mutes WHERE guild_id = '{member.guild.id}' AND user_id = '{member.id}'")
            result = cursor.fetchone()
            if result is not None:
                return 1
            cursor.execute("INSERT INTO mutes VALUES ('{}','{}','{}','{}','{}')".format(member.guild.id, member.id, reason, int(time.time()), minutes))
            cursor.close()
            connect.commit()          
            connect.close()                        
            await asyncio.sleep(minutes)
            
            connected = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
            cursor1 = connected.cursor()
            cursor1.execute(f"DELETE FROM mutes WHERE guild_id = '{member.guild.id}' AND user_id = '{member.id}'")
            cursor1.close()
            await member.remove_roles(role)
            connected.commit()         
            connected.close()
            
        #except:
            #pass


    @commands.command(pass_context=True)
    async def mute(self, ctx, member:discord.Member=None,time:int=None,formats=None,*,reason=None):
        #try:
            author = ctx.message.author
            if author.guild_permissions.kick_members:
                if member is None:
                    return await ctx.send("bot: Укажите пользователя")
                if time is None or formats is None:
                    return await ctx.send("bot: Укажите время мута и его формат (m - минуты, h - часы, d - дни)")

                secs = db.convert_to_secs(formats, time)
                if secs > 432000:
                    return await ctx.send("bot: Максимальное время мута - 5 дней (7200 минут или 120 часов)")

                await ctx.send(f"bot: Пользователь был замьючен по причине: {reason}")     
                res = await mod.tempmute(self, member, secs,reason)
                if res == 1:
                    return await ctx.send("bot: Пользователь уже замьючен")                
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Кикать участников**.")
        #except: 
            # await ctx.send("bot: Ошибка в аргументе или недостаточно прав")
    

    

    


def setup(bot):
    bot.add_cog(mod(bot))
