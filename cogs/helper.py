import discord
from discord.ext import commands
from scripts import help


class helper(commands.Cog):
    def __init__(self,bot):
        self.bot = bot
        
    @commands.group(invoke_without_command=True) # Команда Help
    async def help(self, ctx):
        #connect = sqlite3.connect(db.main)
        #cursor = connect.cursor()
        #cursor.execute(db.select_table("prefixes","prefix","guild_id", ctx.guild.id))
        #res = cursor.fetchone()
        #cursor.close()
        #connect.close()
        #if res is None:
        #    res = "$"
        await ctx.send(help.categories.format("$", "$"))
    
    @help.command(pass_context=True)
    async def userban(self, ctx):
        await ctx.send(help.userban)
    @help.command(pass_context=True)
    async def userdel(self, ctx):
        await ctx.send(help.userdel)
    @help.command(pass_context=True)
    async def clear(self, ctx):
        await ctx.send(help.clear)
    @help.command(pass_context=True)
    async def mute(self, ctx):
        await ctx.send(help.mute)
    @help.command(pass_context=True)
    async def warnings(self, ctx):
        await ctx.send(help.warnings)
    @help.command(pass_context=True)
    async def warn(self, ctx):
        await ctx.send(help.warn)
    

    @help.command(pass_context=True)
    async def welcome(self, ctx):
        await ctx.send(help.welcome)
    @help.command(pass_context=True)
    async def goodbye(self, ctx):
        await ctx.send(help.goodbye)
    @help.command(pass_context=True)
    async def poll(self, ctx):
        await ctx.send(help.poll)
    @help.command(pass_context=True)
    async def verify(self, ctx):
        await ctx.send(help.verify)
    @help.command(pass_context=True)
    async def prefix(self, ctx):
        await ctx.send(help.prefix)

    @help.command(pass_context=True)
    async def echo(self, ctx):
        await ctx.send(help.echo)
    @help.command(pass_context=True)
    async def embed(self, ctx):
        await ctx.send(help.embed)
    @help.command(pass_context=True)
    async def remind(self, ctx):
        await ctx.send(help.remind)
    @help.command(pass_context=True)
    async def wiki(self, ctx):
        await ctx.send(help.wiki)

    @help.command(pass_context=True)
    async def load0x0(self, ctx):
        await ctx.send(help.load0x0)
    @help.command(pass_context=True)
    async def shorten0x0(self, ctx):
        await ctx.send(help.shorten0x0)
    
    @help.command(pass_context=True)
    async def ask(self, ctx):
        await ctx.send(help.ask)
    @help.command(pass_context=True)
    async def opennews(self, ctx):
        await ctx.send(help.opennews)


    @help.command(pass_context=True)
    async def who(self, ctx):
        await ctx.send(help.who)
    @help.command(pass_context=True)
    async def avatar(self, ctx):
        await ctx.send(help.avatar)
    @help.command(pass_context=True)
    async def neofetch(self, ctx):
        await ctx.send(help.neofetch)
    @help.command(pass_context=True)
    async def voicedemo(self, ctx):
        await ctx.send(help.voicedemo)

    @commands.command()
    async def version(self, ctx):
        path = "scripts/version.txt"
        with open(path, "r") as file:
            ver = file.readline()
        vers = discord.Embed(title="Текущая версия", description=ver, color=0xd12ec9)
        await ctx.send(embed=vers)
  
    @commands.command()
    async def info(self, ctx):
        about = discord.Embed(title="KonsoleBot", description="Бот, пародирующий терминал UNIX и оболочку bash. Написано на Python + MySQL", color=0xfc521e)    
        about.add_field(name="Разработчики", value="NigamanRPG#6937 - Основатель \n suxin#5004 - Разработка отдельных модулей \n k0tletka#4340 - Хостинг, разработчик", inline=False)
        about.add_field(name="Репозиторий", value="https://computerteam.tk:4600/konsolebot/KonsoleBot-Discord", inline=False)
        about.add_field(name="Сообщить о баге/проблеме", value="1. NigamanRPG#6937 (Личные сообщения) \n2. Создать задачу https://computerteam.tk:4600/nigaman/KonsoleBot-Discord", inline=False) 
        about.add_field(name="Сервер-партнёр", value="https://discord.gg/5JEb7ju", inline=False)
        await ctx.send(embed=about)

def setup(bot):
    bot.add_cog(helper(bot))
