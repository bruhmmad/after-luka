import os
import psycopg
from dotenv import load_dotenv
import gspread

load_dotenv()

conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="after_luka",
    user="postgres",
    password=os.getenv("DB_PASSWORD"),
)

gc = gspread.service_account(filename="service_account.json")
sheet = gc.open_by_key("1I89F2YK7Cp0-ZWphdWT2vddllxyxuVEtpDzT3TIvang").sheet1

cur = conn.execute("select * from dashboard_games order by full_name, career_game")
rows = cur.fetchall()
header = [col.name for col in cur.description]

data = [header]
for row in rows:
    data.append([str(value) for value in row])

sheet.update(data, "A1", value_input_option="USER_ENTERED")
print("rows sent:", len(rows))

conn.close()