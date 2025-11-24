# This file is to create database in the local machine if not created yet
import os
from dotenv import load_dotenv
import pymysql

load_dotenv()
with open('course_planner/database.sql', 'r') as f:
    sql_commands = f.read()

connection = pymysql.connect(
    host=os.getenv("DB_HOST", ""),
    user=os.getenv("DB_USER", ""),
    password=os.getenv("DB_PASSWORD", ""))

cursor = connection.cursor()
cursor.execute("DROP DATABASE IF EXISTS courseplannerdatabase")
cursor.execute("CREATE DATABASE courseplannerdatabase")
cursor.execute("USE courseplannerdatabase")

for command in sql_commands.split(';'):
    if command.strip():
        cursor.execute(command)

connection.commit()
cursor.close()
connection.close()