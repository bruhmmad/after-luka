import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="after_luka",
    user="postgres",
    password=os.getenv("DB_PASSWORD"),
)

result = conn.execute("select count(*) from games").fetchone()
print(result)

conn.close()