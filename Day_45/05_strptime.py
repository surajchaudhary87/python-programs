from datetime import datetime

date_string = "15-08-2026"

my_date = datetime.strptime(date_string, "%d-%m-%Y")

print(my_date)
print(my_date.year)