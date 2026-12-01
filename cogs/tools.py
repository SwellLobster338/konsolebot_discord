import asyncio
import os
import random

import requests

import discord
import wikipedia
from discord.ext import commands
from scripts import blacklist, help


class tools(commands.Cog):
    def __init__(self,bot):
        self.bot = bot

    @commands.command()
    async def embed(self,ctx, name=None,*, content=None):
        try:
            creator = discord.Embed(title=name, description=content)
            await ctx.send(embed = creator)
        except:
            await ctx.send("bot: Отсутствует аргумент или недостаточно прав")

    @commands.group(invoke_without_command=True)
    async def remind(self, ctx):
        await ctx.send(help.remind)

    @remind.command()
    async def me(self,ctx, time:int=None,*, content=None):
        try:
            author = ctx.message.author
            if time > 4320:
                return await ctx.send("bot: Слишком большое время напоминания. Максимум - 3 дня(4320 минут).")
            if time <= 0:
                return await ctx.send("bot: Минимальное время напоминания - 1 минута")
            seconds = time * 60
            for item in blacklist.list:
                if content in item:
                    return await ctx.send("bot: Недостаточно прав для использования данного текста")
            await ctx.send(f"bot: Напоминание успешно установлено, сработает через {time} минут")
            await asyncio.sleep(seconds)
            await ctx.send(f"<:alarm_clock:664007109188255745> **Напоминание для {author.mention} :** {content}")
        except:
            await ctx.send("bot: Отсутствует аргумент или недостаточно прав")

    @remind.command()
    async def role(self,ctx,role:discord.Role, time:int=None,*, content=None):
        try:
            if time > 4320:
                return await ctx.send("bot: Слишком большое время напоминания. Максимум - 3 дня(4320 минут).")
            if time <= 0:
                return await ctx.send("bot: Минимальное время напоминания - 1 минута")
            seconds = time * 60
            for item in blacklist.list:
                if content in item:
                    return await ctx.send("bot: Недостаточно прав для использования данного текста")
            if role.mentionable == True:
                await ctx.send(f"bot: Напоминание успешно установлено, сработает через {time} минут")
                await asyncio.sleep(seconds)
                await ctx.send(f"<:alarm_clock:664007109188255745> **Напоминание для {role.mention} :** {content}")
            else:
                await ctx.send("bot: Недостаточно прав. Выберите другую роль.")
        except:
            await ctx.send("bot: Отсутствует аргумент или недостаточно прав")
  
    @commands.command()
    async def wiki(self,ctx,*, searcher=None):
        try:
            async with ctx.typing():
                wikipedia.set_lang("ru")
                req = wikipedia.page(searcher)
                wikip = discord.Embed(title=req.title, description=req.content.split('.')[1], url=req.url, color=0x269926)          
                await ctx.send(embed=wikip)
        except wikipedia.exceptions.PageError:
            await ctx.send("Wikipedia: Страницы по данному запросу не обнаружено")
        except:
            await ctx.send("bot: Отсутствует аргумент или недостаточно прав")
        
    @commands.command(pass_context=True)
    async def echo(self, ctx,*, arg=None):
        try:
            for item in blacklist.list:
                if arg in item:
                    return await ctx.send("bot: Недостаточно прав для использования данного текста")
            await ctx.send(arg)
        except:
            await ctx.send("bot: Отсутствует аргумент или недостаточно прав")

    @commands.command(pass_context=True)
    async def load0x0(self, ctx,*, text=None):
        try:
            path = f"./scripts/cache/user_{random.randint(0,10000)}.txt"
            with open(path, "a") as f:
                f.write(text)
            files = {'file': open(path, 'rb')}
            r = requests.post("https://0x0.st", files=files)
            os.remove(path)
            await ctx.send(f"📁 Ваш текст был успешно загружен на 0x0.st: {r.text}")
        except:
            await ctx.send("bot: Отсутствует аргумент или недостаточно прав")

    @commands.command(pass_context=True)
    async def shorten0x0(self, ctx,*, link=None):
        try:
            if link is None:
                return await ctx.send("bot: Укажите ссылку")
            links = {'shorten': link}
            link = requests.head(link)
            r = requests.post("https://0x0.st", data=links)
            await ctx.send(f"✂️ Ваша ссылка была укорочена: {r.text}")
        except:
            await ctx.send("bot: Отсутствует аргумент или ошибка в URL")
    





        
    

def setup(bot):
    bot.add_cog(tools(bot))
