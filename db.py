import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="clmsuser",       # 👈 your MySQL username
        password="clmspass",   # 👈 your MySQL password
        database="lensorder",
        auth_plugin='mysql_native_password'
    )
