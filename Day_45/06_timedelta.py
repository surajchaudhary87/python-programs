from datetime import date, timedelta

today = date.today()

tomorrow = today + timedelta(days=1)
yesterday = today - timedelta(days=1)
next_week = today + timedelta(weeks=1)

print("Today:", today)
print("Tomorrow:", tomorrow)
print("Yesterday:", yesterday)
print("Next Week:", next_week)

date1 = date(2026, 11, 23)
date2 = date(2026, 12, 1)

difference = date2 - date1

print("Difference:", difference.days, "days")