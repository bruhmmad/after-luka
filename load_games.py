import os
import psycopg
from dotenv import load_dotenv
import pandas as pd

load_dotenv()

conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="after_luka",
    user="postgres",
    password=os.getenv("DB_PASSWORD"),
)

games = pd.read_csv("games.csv", dtype={"Game_ID": str})
rows = games.values.tolist()

placeholders = ", ".join(["%s"] * len(games.columns))
sql = f"INSERT INTO games VALUES ({placeholders}) ON CONFLICT (player_id, game_id) DO NOTHING"

cur = conn.cursor()
cur.executemany(sql, rows)
print("new games added:", cur.rowcount)

conn.commit()
conn.close()