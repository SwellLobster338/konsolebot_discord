import random
import urllib.request

from bs4 import BeautifulSoup

import discord
from discord.ext import commands


class fun(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(pass_context=True)
    async def ask(self, ctx, *, quest=None):
        try:
            if quest is None:
                return await ctx.send("bot: Задайте ваш вопрос")
            answers = ["Думаю да", "Точно нет",
                       "Больше да, чем нет", "И да, и нет"]
            result = answers[hash(quest) % len(answers)]
            await ctx.send(f"> {quest}\n {result}")
        except:
            await ctx.send("bot: Отсутствует аргумент или недостаточно прав")

    @commands.command(pass_context=True)
    async def opennews(self, ctx):
        feed = "https://www.opennet.ru/opennews/opennews_mini_noadv.rss"
        icon = "https://cdn.discordapp.com/attachments/676369063748042762/676369072442703893/twitter_400x400.png"

        req = urllib.request.urlopen(feed)
        xml = req.read()
        pars = BeautifulSoup(xml, "xml")
        news = pars.find_all("item")
        one = random.choice(news)
        title = one.find("title").get_text()
        desc = one.find("description").get_text()
        link = one.find("link").get_text()
        opennet = discord.Embed(title=title, url=link, description=desc,
                                color=0xeb8813)
        opennet.set_author(name="OpenNet Mini News", icon_url=icon)
        opennet.set_footer(text="Все новости взяты с Opennet")
        await ctx.send(embed=opennet)


def setup(bot):
    bot.add_cog(fun(bot))
