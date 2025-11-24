from flask import Flask
import pymysql

app = Flask(__name__)

from course_planner import routes