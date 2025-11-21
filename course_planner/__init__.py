from flask import Flask
import pymysql

app = Flask(__name__)

connection = pymysql.connect(
    host="localhost",
    user="root",
    password="password1234"
)

from course_planner import routes