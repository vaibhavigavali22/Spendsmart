
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        port=3308,
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="spendsmart_db"
    )
    return connection
