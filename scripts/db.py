import json

import pymysql


def convert_to_secs(format, time):
    if format == "d":
        secs = time*86400
    elif format == "h":
        secs = time*3600
    elif format == "m":
        secs = time*60
    return secs

def insert_table(table_name, name1, name2):
    insert = f"INSERT INTO {table_name}({name1}, {name2}) VALUES(%s, %s)"
    return insert

def select_table(table_name, name1, name2, nm2):
    select = f"SELECT {name1} FROM {table_name} WHERE {name2} = {nm2}"
    return select

def delete_table(table_name, name1, nm1):
    delete = f"DELETE FROM {table_name} WHERE {name1} = {nm1}"
    return delete

def control():
    json_config_file = './db/config.json'
    jsonconfig = {}
    with open(json_config_file, 'r') as file:
        jsonconfig = json.load(file)
    base = pymysql.connect(jsonconfig["HOSTNAME"], jsonconfig["USERNAME"], jsonconfig["PASSWD"], jsonconfig["DB"])
    cursor = base.cursor()
    tables1 = ["welcome", "goodbye"]
    for table1 in tables1:
        cursor.execute(f"CREATE TABLE IF NOT EXISTS {table1}(guild_id TEXT, channel_id TEXT, text TEXT)")
    tables2 = ["verify", "autoroles"]
    for table2 in tables2:
        cursor.execute(f"CREATE TABLE IF NOT EXISTS {table2}(guild_id TEXT, role_id TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS submit(guild_id TEXT, channel_id TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS prefixes(guild_id TEXT, prefix TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS save_state(guild_id TEXT, state TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS save_roles(guild_id TEXT, user_id TEXT, roles TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS warns(guild_id TEXT, user_id TEXT, warn_reason TEXT, warn_date TEXT, warn_id INT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS mutes(guild_id TEXT, user_id TEXT, reason TEXT, unix_time INT, mute_time INT)")
    base.commit()
    cursor.close()
    base.close()
