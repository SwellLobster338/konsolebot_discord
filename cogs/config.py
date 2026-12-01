import json
import random

from PIL import Image, ImageDraw, ImageFont

import discord
import pymysql
from discord.ext import commands
from scripts import db


class config(commands.Cog):
    def __init__(self,bot):
        self.bot = bot
    
    json_config_file = './db/config.json'
    global jsonconfig
    jsonconfig = {}
    with open(json_config_file, 'r') as file:
        jsonconfig = json.load(file)
    
    @commands.command()
    async def prefix(self,ctx,*, prefix_n=None):
        try:
            return await ctx.send("bot: Команда временно отключена")
            author = ctx.message.author
            if author.guild_permissions.administrator:
                if prefix_n is None:
                    return await ctx.send("bot: Укажите префикс")
                connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = connect.cursor()
                cursor.execute(db.select_table("prefixes", "prefix", "guild_id", ctx.guild.id))     
                result = cursor.fetchone()
                if result is None:
                    val = (ctx.guild.id, prefix_n)
                    cursor.execute(db.insert_table("prefixes","guild_id","prefix"), val)
                else:
                    cursor.execute("UPDATE prefixes SET prefix = '{}' WHERE guild_id = '{}'".format(prefix_n, ctx.guild.id))  
                connect.commit()
                cursor.close()
                connect.close()
                await ctx.send(f"bot: Префикс для данной гильдии был изменён на ``{prefix_n}``")
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Администратор**.")
        except:
           await ctx.send("bot: Ошибка в аргументе или недостаточно прав")

    @commands.group(invoke_without_command=True)
    async def verify(self, ctx):
        try:
            conn = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
            cursor = conn.cursor()
            cursor.execute(db.select_table("verify", "role_id", "guild_id", ctx.guild.id))
            res = cursor.fetchone()
            if res is None:
                return await ctx.send("bot: Роль для верификации не назначена. Обратитесь к администратору гильдии.")
            role = discord.utils.get(ctx.guild.roles, id=int(res[0]))
            if role in ctx.author.roles:
                return await ctx.send("bot: У вас уже есть необходимая роль")
            passcode=""
            indent=5
            rng = random.randint(4,6)
            length = 30 * rng
            fnt = ImageFont.truetype('captcha/govnofont.ttf', 68)
            img = Image.new('RGB', (length, 70), color = (255, 255, 255))
            d = ImageDraw.Draw(img)
            for u in range(rng):
                u = str(random.randint(0, 9))
                d.text((indent, random.randint(0, 10)), u, font=fnt, fill=(0, 0, 0))
                passcode = passcode + u
                indent = indent + 26 
            path = f'captcha/captcha.png'            
            img.save(path)
            await ctx.send("Введите только цифры", file=discord.File(path)) 
            msg = await self.bot.wait_for('message', check=lambda msg: msg.author == ctx.author and msg.channel == ctx.channel, timeout=20.0)
            if int(msg.content) == int(passcode):
                await ctx.message.author.add_roles(role, reason="Verification passed")
                await ctx.send("bot: Верификация успешна. Вы получили роль.")
                await ctx.channel.purge(limit=4)
            else:
                await ctx.send("bot: Капча пройдена неверно")
        except:
            await ctx.send("bot: Неизвестная ошибка. Возможно превышено время ожидания или роль удалена.")



    @verify.command()
    async def role(self, ctx, ver_role: discord.Role=None):
        try:
            author = ctx.message.author
            if author.guild_permissions.administrator:
                conn = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = conn.cursor()
                cursor.execute(db.select_table("verify", "role_id", "guild_id", ctx.guild.id))
                res = cursor.fetchone()
                if res is None:
                    val = (ctx.guild.id, ver_role.id)
                    cursor.execute(db.insert_table("verify", "guild_id", "role_id"), val)
                else:
                    cursor.execute("UPDATE verify SET role_id = '{}' WHERE guild_id = '{}'".format(ver_role.id, ctx.guild.id))
                conn.commit()
                cursor.close()
                conn.close()
                await ctx.send(f"bot: Для верификации была установлена роль ``{ver_role.name}``")
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Администратор**.")
        except:
            await ctx.send("bot: Ошибка в аргументе или недостаточно прав")
        

    @verify.command(pass_context=True)
    async def clear(self, ctx):
        try:
            author = ctx.message.author
            if author.guild_permissions.administrator:
                connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = connect.cursor()
                cursor.execute(db.select_table("verify", "role_id", "guild_id", ctx.guild.id))
                result = cursor.fetchone()
                if result is None:
                    await ctx.send("bot: Запись для данного сервера не обнаружена. Делать больше нечего.")
                else:
                    cursor.execute(db.delete_table("verify", "guild_id", ctx.guild.id))
                    await ctx.send("bot: Запись для данного сервера была успешно очищена")  
                connect.commit()
                cursor.close()
                connect.close()        
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Администратор**.")
        except:
            await ctx.send("bot: Неизвестная ошибка")

    @commands.command(pass_context=True)
    async def save_role(self, ctx,*, arg=None):
        try:
            author = ctx.message.author
            if author.guild_permissions.administrator:  
                connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = connect.cursor()
                cursor.execute(db.select_table("save_state", "state", "guild_id", ctx.guild.id))
                res = cursor.fetchone()            
                if arg == "enable":
                    if res is not None:
                        return await ctx.send("bot: Режим сохранения ролей уже включен")
                    val = (ctx.guild.id, arg)
                    cursor.execute(db.insert_table("save_state", "guild_id", "state"), val)
                    await ctx.send("bot: Режим сохранения ролей успешно включен") 
                elif arg == "disable":    
                    if res is None:
                        return await ctx.send("bot: Режим сохранения ролей уже выключен")     
                    cursor.execute(db.delete_table("save_state", "guild_id", ctx.guild.id))
                    await ctx.send("bot: Режим сохранения ролей успешно выключен")
                else:
                    await ctx.send("bot: Указано неверное значение аргумента")
                connect.commit()
                cursor.close()
                connect.close()               
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Администратор**.")
        except:
            await ctx.send("bot: Неизвестная ошибка")
              

    

def setup(bot):
    bot.add_cog(config(bot))
