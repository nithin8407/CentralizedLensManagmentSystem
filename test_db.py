import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="clmsuser",         # 👈 use the new user you created
        password="clmspass",     # 👈 actual password, not placeholder
        database="clms",
        auth_plugin='mysql_native_password'  # 👈 ensures correct authentication
    )
    print("✅ Connected successfully!")
    conn.close()
except mysql.connector.Error as e:
    print("❌ Connection failed:", e)
