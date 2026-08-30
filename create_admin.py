import os
import pymysql
from werkzeug.security import generate_password_hash
from dotenv import load_dotenv

load_dotenv()

db = pymysql.connect(
    host=os.getenv("MYSQL_HOST", "localhost"),
    user=os.getenv("MYSQL_USER", "root"),
    password=os.getenv("MYSQL_PASSWORD", ""),
    database=os.getenv("MYSQL_DB", "cloud_test_db"),
    cursorclass=pymysql.cursors.DictCursor,
    autocommit=True
)

username = "admin"
email = "admin@example.com"
password = "admin123"

with db.cursor() as cur:
    cur.execute("SELECT id FROM users WHERE username=%s", (username,))
    if cur.fetchone():
        print("Admin already exists.")
    else:
        cur.execute(
            "INSERT INTO users (username,email,password_hash,role) VALUES (%s,%s,%s,'admin')",
            (username, email, generate_password_hash(password))
        )
        print("Admin created: admin / admin123")

db.close()
