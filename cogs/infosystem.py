import discord
from discord.ext import commands


class infosystem(commands.Cog):
    def __init__(self,bot):
        self.bot = bot

    @commands.command()
    async def who(self, ctx, member:discord.Member=None):
        try:
            if member is None:
                member = ctx.message.author                 
            roles = member.roles
            for role in roles:
                role = role.mention
            status = {"online":"<:online:693134729230417930> В сети", "idle":"Не активен <:idle:693134714202095698>", 
            "dnd":"<:dnd:693134729637265518> Не беспокоить", "offline":"<:off:693134713665355776> Оффлайн"}
            status_ch = status[f"{member.status}"]
            neoembed = discord.Embed(title="Информация о пользователе", color=0x00ff00)
            neoembed.add_field(name="Тэг", value=f"{member} {status_ch}", inline=False)
            neoembed.add_field(name="Локальный Ник-Нейм", value=member.nick, inline=False)
            neoembed.add_field(name="ID пользователя", value=member.id, inline=False)
            neoembed.add_field(name="Дата прихода", value=member.joined_at, inline=False)
            neoembed.add_field(name="Дата создания аккаунта", value=member.created_at, inline=False)
            neoembed.add_field(name="Главная роль", value=role, inline=False)
            neoembed.add_field(name="Активити", value=member.activity, inline=False)
            neoembed.set_thumbnail(url=member.avatar_url)
            await ctx.send(embed=neoembed)
        except:
            await ctx.send("bot: Отсутствует аргумент или недостаточно прав")


    @commands.command()
    async def avatar(self, ctx, member : discord.Member=None):
        try:
            if member is None:
                member = ctx.message.author
            avaembed = discord.Embed(title=f"Аватар пользователя {member}",color=0x00ff00)
            avaembed.set_image(url=member.avatar_url)
            avaembed.set_footer(text=f"ID пользователя: {member.id}")
            await ctx.send(embed=avaembed)
        except:
            await ctx.send("bot: Отсутствует аргумент или недостаточно прав")
    


    @commands.command()
    async def neofetch(self, ctx):
        try:
            member = ctx.message.author
            servinfo = discord.Embed(title="Информация о сервере", color=0x00ff00)
            servinfo.set_author(name=f"{member.guild}", icon_url=f"{member.guild.icon_url}")
            servinfo.add_field(name="Регион", value=f"{member.guild.region}", inline=True)
            servinfo.set_thumbnail(url=f"{member.guild.icon_url}")
            servinfo.add_field(name="Владелец", value=f"{member.guild.owner.mention}", inline=True)
            servinfo.add_field(name="Уровень защиты", value=f"{member.guild.verification_level}", inline=False)
            servinfo.add_field(name="Пользователей", value=f"{member.guild.member_count}", inline=True)
            servinfo.add_field(name="ID", value=f"{member.guild.id}", inline=False)
            await ctx.send(embed=servinfo)
        except:
            await ctx.send("bot: Отсутствует аргумент или недостаточно прав")
    
    @commands.command(pass_context=True)
    async def voicedemo(self,ctx, voice: discord.VoiceChannel=None):
        try:
            if voice is None:
                return await ctx.send("bot: Укажите голосовой канал")
            member = ctx.message.author
            await ctx.send(f"**Ссылка на демонстрацию экрана в канале {voice.mention}**: https://discordapp.com/channels/{member.guild.id}/{voice.id}")
        except:
            await ctx.send("bot: Отсутствует аргумент или недостаточно прав")




def setup(bot):
    bot.add_cog(infosystem(bot)) 
