# This file is to create database in the local machine if not created yet
import os
from dotenv import load_dotenv
import pymysql

load_dotenv()

connection = pymysql.connect(
    host=os.getenv("DB_HOST", ""),
    user=os.getenv("DB_USER", ""),
    password=os.getenv("DB_PASSWORD", ""))

cursor = connection.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS courseplannerdatabase")
cursor.close()
connection.close()