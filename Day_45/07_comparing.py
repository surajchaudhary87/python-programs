from datetime import date

date1 = date(2026, 11, 23)
date2 = date(2026, 12, 1)

if date1 < date2:
    print("Date 1 is earlier")

elif date1 > date2:
    print("Date 1 is later")

else:
    print("Both dates are equal")