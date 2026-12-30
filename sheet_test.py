import gspread

gc = gspread.service_account(filename="service_account.json")
sheet = gc.open_by_key("1I89F2YK7Cp0-ZWphdWT2vddllxyxuVEtpDzT3TIvang").sheet1

print(sheet.acell("A1").value)