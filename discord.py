#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import asyncio
import pymysql
import time
import discord

initial_extensions = ["cogs.mod",         # Модуль модерации
                      "cogs.minigames",   # Модуль мини-игр
                      "cogs.fun",         # Модуль фана
                      "cogs.infosystem",  # Модуль инфосистемы
                      "cogs.goodbye",     # Модуль прощальных сообщений
                      "cogs.welcome",     # Модуль приветственных сообщений
                      "cogs.submits",     # Модуль голосований/предложений
                      "cogs.tools",       # Модуль инструментов
                      "cogs.helper",      # Модуль help
                      "cogs.sudo",        # Модуль суперпользователей
                      "cogs.config",      # Модуль конфигурации
                      "cogs.autorole",    # Автоматическая выдача ролей при входе
                      "cogs.warns"]       # Модуль предупреждений
def init():
    global jsonconfig
    jsonconfig = load_config()

    global bot
    intents = discord.Intents().all()
    bot = commands.Bot(command_prefix="$",intents=intents)
    bot.remove_command("help")
def main():
    for extension in initial_extensions:
        try:
            bot.load_extension(extension)
            print(f"[OK] Модуль {extension} успешно загрузился")
            print("-" * 40)
        except Exception as e:
            print(f"Модуль {extension} не может загрузиться")
            raise e
            bot.run(["токен бота сюда"])
async def on_ready():
    db.control()
    print(f"[MODULES] Загружено {len(initial_extensions)} модулей")
    print("[MySQL] Таблицы проверены")
    print(f"[CONNECT] Соединение с {bot.user.name}")
    print("[SUCCESS] Бот запущен")  # Вывод информации о запуске
    await bot.change_presence(status=discord.Status.online, activity=discord.Game("KDE"))
    connect = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
    cursor = connect.cursor()
    cursor.execute("SELECT * FROM mutes")
    result = cursor.fetchall()
    if str(result) != "()":
        print(f"[MUTE] Обнаружено {len(result)} замьюченных")
        for member in result:
            guild = bot.get_guild(int(member[0]))
            user = guild.get_member(int(member[1]))
            role = discord.utils.get(guild.roles, name="Muted")
            if member[3] + member[4] <= int(time.time()):
                await user.remove_roles(role)
                cursor.execute(f"DELETE FROM mutes WHERE guild_id = {guild.id} AND user_id = {user.id}")
                connect.commit()
            else:
                await asyncio.sleep((member[3]+member[4])-int(time.time()))
                await user.remove_roles(role)
                cursor.execute(f"DELETE FROM mutes WHERE guild_id = {guild.id} AND user_id = {user.id}")
                connect.commit()@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.BadArgument):
        return await ctx.send("bot: Один из обязательных аргументов неверный")
    if isinstance(error, commands.CommandNotFound):
        return
    glogs = bot.get_channel(айди канала с логами сюда)
    await glogs.send(f":exclamation: Ошибка! ```{error}```")
    
if __name__ == '__main__':
    main()

                
