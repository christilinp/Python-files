import datetime

today=datetime.date.today()
one_day=datetime.timedelta(days=1)

print("Yesterday:",today-one_day)
print("Today:",today)
print("Tomorrow:",today+one_day)
