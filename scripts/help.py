categories = """
```bash
# konsolebot help (command list)```
Префикс: ``{}``
Подробнее: ``{}help <Command>``
``<ARG>`` - Обязательный аргумент
``[ARG]`` - Необязательный аргумент

**1. Moderation** - ``userban``, ``userdel``, ``clear``, ``mute``, ``warnings``, ``warn``
**2. Config** - ``welcome``, ``goodbye``, ``prefix`` (temporarily disabled), ``poll``, ``verify``, ``save_role``, ``autorole``
**3. Tools** - ``echo``, ``embed``, ``remind``, ``wiki``
**4. 0x0** - ``load0x0``, ``shorten0x0``
**5. Minigames** - ``roll``, ``coin``, ``casino``
**6. Fun** - ``ask``, ``opennews``
**7. Information** - ``who``, ``avatar``, ``neofetch``, ``voicedemo``
```bash
# Были переименованы некоторые команды```"""

# Moderation
userban = """
**userban** - Забанить пользователя
**Использование:** ``userban <User> [Reason]``"""
userdel = """
**userdel** - Кикнуть пользователя
**Использование:** ``userdel <User> [Reason]``"""
clear = """
**clear** - Очистить сообщения (определённого пользователя)
**Использование:** 
``clear <Amount>``
``clear user <User> <Amount>``"""
mute = """
**mute** - Замутить/Заглушить пользователя
**Использование:** ``mute <User> <Time m(in), h(our), d(ay), s(econds)> [Reason]``"""
warnings = """
**warnings** - Просмотреть предупреждения пользователя
**Использование:** ``warnings <User> [Reason]``

**warnings notify** - Назначить канал для уведомлений о предупреждениях
**Использование:** ``warnings notify <TextChannel>``"""
warn = """**warn** - Выдать/Снять предупреждение пользователю
**Использование:** 
``warn <User> [Reason]`` - выдать предупреждение
``warn rm <User> <WarnID>`` - снять предупреждение"""


#Config
save_role = """
**save_role** - Включить/Выключить режим сохранения ролей
**Использование:**
``save_role enable`` - Включить режим сохранения ролей
``save_role disable`` - Выключить режим сохранения ролей"""
autorole = """
**autorole** - Назначить автороль для выдачи
Использование:
``autorole [Role]`` - Назначить автороль
``autorole clear`` - Отключить автороль"""
welcome = """
**welcome** - Назначение канала и текста для приветственных сообщений
**Использование:**
``welcome channel <TextChannel>`` - Назначить канал для привет. сообщений
``welcome text <Text>`` - Назначить текст для привет. сообщений
``welcome clear`` - Отключить привет. сообщения
**Переменные для text:**
``{MEMBER}`` - тэг пользователя
``{MENTION}`` - упомянуть пользователя"""
goodbye = """
**goodbye** - Назначение канала и текста для прощальных сообщений
``goodbye channel <TextChannel>`` - Назначить канал для прощальных сообщений
``goodbye text <Text>`` - Назначить текст для прощальных сообщений
``goodbye clear`` - Отключить прощальные сообщения
**Переменные для text:**
``{MEMBER}`` - тэг пользователя
``{MENTION}`` - упомянуть пользователя"""
poll = """
**poll** - Создать голосование
``sub channel <TextChannel>`` - назначить канал для голосований
``sub clear`` - Отключить голосования
``sub create <Content>`` - создать голосование"""
verify = """
**verify** - Верификация с использованием капчи
``verify`` - Пройти верификацию
``verify role <Role>`` - Назначить роль для верификации
``verify clear`` - Отключить верификацию"""
prefix = """
Команда временно отключена"""

# Tools
echo = """
**echo** - Вывести сообщение от имени бота
**Использование:** ``echo <Text>``"""
embed = """
**embed** - Создать Embed-сообщение
**Использование:** ``embed <Title> <Content>``"""
remind = """
**remind** - Создать напоминание
Использование: ``remind me <Time m(in), h(our), d(ay), s(econds)> <Message>``
``remind role <role> <Time m(in), h(our), d(ay), s(econds)> <Message>``"""
wiki = """
**wiki** - Поиск информации на сайте Wikipedia
Использование: ``wiki <Request>``"""

# 0x0
load0x0 = """
**load0x0** - Загрузить текст на 0x0.st
**Использование:** ``load0x0 <Text>``"""
shorten0x0 = """
**shorten0x0** - Укоротить ссылку через 0x0.st
**Использование:** ``shorten0x0 <Link>``"""

# Fun
ask = """
**ask** - Задать вопрос боту
**Использование:** ``ask <Question>``"""
opennews = """
**opennews** - Получение новостей с ресурса opennet
**Использование:** ``opennews``"""

# Information
who = """
**who** - Получить информацию о пользователе
**Использование:** ``who <User>``"""
avatar = """
**avatar** - Получить аватар пользователя
**Использование:** ``avatar <User>``"""
neofetch = """
**neofetch** - Получить информацию о гильдии
**Использование:** ``neofetch``"""
voicedemo = """
**voicedemo** - Получить ссылку для демонстрации экрана в голосовом канале
**Использование:** ``voicedemo <VoiceChannel>``"""
