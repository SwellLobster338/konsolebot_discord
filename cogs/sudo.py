import json

import pymysql
from discord.ext import commands
from scripts import help, superusers


class sudo(commands.Cog):
    def __init__(self,bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_guild_join(self, guild):
        channel = self.bot.get_channel(681200133551030418)
        await channel.send(f"<:inbox_tray:705454905955188747> [JOIN GUILD] Бот был добавлен на новую гильдию: {guild} (ID: {guild.id})")

    @commands.Cog.listener()
    async def on_guild_remove(self, guild):
        channel = self.bot.get_channel(681200133551030418)
        await channel.send(f"<:outbox_tray:705454905955188747> [REMOVE FROM GUILD] Бот был удалён из гильдии: {guild} (ID: {guild.id})")
 
    @commands.group(invoke_without_command=True)    
    async def sudo(self, ctx):
        await ctx.send(help.sudo)

    @sudo.command()
    async def shutdown(self, ctx): # Команда для выключения бота
        author = ctx.message.author
        if str(author.id) in superusers.users:
            await ctx.send("Выключение бота")
            text = f"[SHUTDOWN] Выключение бота через Discord. Выключивший: {author}"
            print(text)
            glogs = self.bot.get_channel(705454905955188747)
            await glogs.send(text)
            await ctx.bot.logout()
        else:
            await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Суперпользователь**.")
    
    @sudo.command()
    async def restart(self, ctx,*, name=None):
        try:
            author = ctx.message.author
            if str(author.id) in superusers.users:
                self.bot.unload_extension(f"cogs.{name}")
                self.bot.load_extension(f"cogs.{name}")
                await ctx.send(f"bot: Модуль {name} перезагружен")
                print(f"[RELOAD] Перезагрузка модуля {name}")
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Суперпользователь**.")
        except:
            await ctx.send("bot: Ошибка в аргументе или недостаточно прав")
    
    @sudo.command()
    async def stop(self, ctx,*, name=None):
        try:
            author = ctx.message.author
            if str(author.id) in superusers.users:
                self.bot.unload_extension(f"cogs.{name}")
                await ctx.send(f"bot: Модуль {name} отключен")
                print(f"[UNLOAD] Отключение модуля {name}")
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Суперпользователь**.")
        except:
            await ctx.send("bot: Ошибка в аргументе или недостаточно прав")
    
    @sudo.command()
    async def start(self, ctx,*, name=None):
        try:
            author = ctx.message.author
            if str(author.id) in superusers.users:
                self.bot.load_extension(f"cogs.{name}")
                await ctx.send(f"bot: Модуль {name} подключен")
                print(f"[LOAD] Подключение модуля {name}")
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Суперпользователь**.")
        except:
            await ctx.send("bot: Ошибка в аргументе или недостаточно прав")

    @sudo.command()
    async def mysql(self,ctx,*,req):
        try:
            author = ctx.message.author
            if str(author.id) in superusers.users:
                json_config_file = './db/config.json'
                jsonconfig = {}
                with open(json_config_file, 'r') as file:
                    jsonconfig = json.load(file)
                connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
                cursor = connect.cursor()
                cursor.execute(req)
                fetch = cursor.fetchall()
                await ctx.send(fetch)
                connect.commit()
                cursor.close()
                connect.close()
            else:
                await ctx.send("bot: Недостаточно прав для выполнения команды. Необходимые права: **Суперпользователь**.")
        except:
            await ctx.send("bot: Ошибка в аргументе или недостаточно прав")

def setup(bot):
    bot.add_cog(sudo(bot))
