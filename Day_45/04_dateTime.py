from datetime import datetime

now = datetime.now()

print(now.strftime("%d-%m-%Y"))
print(now.strftime("%d %B %Y"))
print(now.strftime("%I:%M %p"))
print(now.strftime("%A"))