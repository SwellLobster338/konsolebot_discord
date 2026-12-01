import json
import datetime
import discord
import pymysql
from discord.ext import commands
from scripts import db

class warns(commands.Cog):
    def __init__(self,bot):
        self.bot = bot

    json_config_file = './db/config.json'
    global jsonconfig 
    jsonconfig = {}
    with open(json_config_file, 'r') as file:
        jsonconfig = json.load(file)
    
    @commands.command(pass_context=True)
    async def warnings(self,ctx,*,user:discord.Member=None):
        try:
            if user is None:
                user = ctx.message.author
            conn = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
            cursor = conn.cursor()
            cursor.execute(f"SELECT warn_reason, warn_date, warn_id FROM warns WHERE guild_id = '{ctx.guild.id}' AND user_id = '{user.id}'")
            res = cursor.fetchall()
            if str(res) == "()":
                return await ctx.send(f"bot: У пользователя отсутствуют предупреждения")
            embed=discord.Embed(title=f"Предупреждения пользователя {user}", description=f"Всего предупреждений: {len(res)}")
            for result in res:      
                embed.add_field(name=f"❗ Предупреждение ID: {result[2]}", value=f"**Причина:** {result[0]} \n**Дата:** {result[1]}", inline=False)
            await ctx.send(embed=embed)
            cursor.close()
            conn.close()
        except:
             await ctx.send("bot: Ошибка в аргументе или недостаточно прав")

        

    @commands.group(invoke_without_command=True)
    async def warn(self,ctx,user:discord.Member=None,*,reason=None):
        try:
            author = ctx.message.author
            if author.guild_permissions.kick_members:
                conn = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = conn.cursor()
                cursor.execute(f"SELECT * FROM warns WHERE guild_id = '{ctx.guild.id}' AND user_id = '{user.id}'")
                res = cursor.fetchall()
                d = datetime.date.today()
                data = f"{d.day}-{d.month}-{d.year}"
                num = len(res) + 1
                cursor.execute("INSERT INTO warns VALUES('{}','{}','{}','{}','{}')".format(ctx.guild.id, user.id, reason, data, num))
                
                cursor.execute(f"SELECT * FROM warns WHERE guild_id = '{ctx.guild.id}' AND user_id = '{user.id}'")
                conn.commit()
                await ctx.send("bot: Предупреждение выдано")
                res2 = cursor.fetchall()
                cursor.close()
                conn.close()
                warns = len(res2)
                if warns % 3 == 0:
                    time = warns/3 * 2 * 3600
                    mod = self.bot.get_cog('mod')
                    await mod.tempmute(user, time, "Lots of warnings typed")
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Кикать участников**.")  
        except:
             await ctx.send("bot: Ошибка в аргументе или недостаточно прав") 
            

    @warn.group(pass_context=True)
    async def rm(self,ctx,user:discord.Member=None,*,number):
        try:
            author = ctx.message.author     
            if author.guild_permissions.administrator:
                connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = connect.cursor()
                cursor.execute("SELECT * FROM warns WHERE guild_id = '{}' AND user_id = '{}' AND warn_id = {}".format(ctx.guild.id, user.id, int(number)))
                res = cursor.fetchone()
                if res is None:
                    return await ctx.send("bot: Данного предупреждения не существует")
                cursor.execute("DELETE FROM warns WHERE guild_id = '{}' AND user_id = '{}' AND warn_id = {}".format(ctx.guild.id, user.id, int(number)))
                connect.commit()
                cursor.close()
                connect.close()
                await ctx.send(f"bot: Предупреждение ID {number} пользователя {user} было удалено")
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Администратор**.")  
        except:
            await ctx.send("bot: Ошибка в аргументе или недостаточно прав")
        

        



def setup(bot):
    bot.add_cog(warns(bot))