import random

import discord
from discord.ext import commands
from scripts import games


class minigames(commands.Cog):
    def __init__(self,bot):
        self.bot = bot

    @commands.command()
    async def roll(self, ctx): 
        kuboid = random.randint(1,6)
        embedkub = discord.Embed(title="<:game_die:643509937892229142> Игра в кубик", color=0x00ff00)
        embedkub.add_field(name="Вам выпало:", value=kuboid, inline=False)
        await ctx.send(embed=embedkub)

    @commands.command()
    async def coin(self, ctx):
        mon = random.choice(games.monet)
        embedmonet = discord.Embed(title="<:moneybag:643869263937011732> Игра в монетку", color=0x00ff00)
        embedmonet.add_field(name="Результат:", value=mon, inline=False)
        await ctx.send(embed=embedmonet)

    @commands.command()
    async def casino(self, ctx):
        kasino1 = random.choice(games.casin_obj)
        kasino2 = random.choice(games.casin_obj)
        kasino3 = random.choice(games.casin_obj)
        embedkas = discord.Embed(title="<:slot_machine:643869263937011732> Казино Три Арча",color=0x00ff00)
        embedkas.add_field(name="Результат:", value=kasino1, inline=True)
        embedkas.add_field(name="Результат:", value=kasino2, inline=True)
        embedkas.add_field(name="Результат:", value=kasino3, inline=True)
        await ctx.send(embed=embedkas)



def setup(bot):
    bot.add_cog(minigames(bot))
