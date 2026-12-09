import time
import datetime

now=datetime.datetime.now()
print("Current date and time:",time.ctime())
print("Current Year:",now.year)
print("Month of the year:",now.strftime("%B"))
print("Week number of the year:",now.strftime("%W"))
print("Weekday of the week:",now.weekday())
print("Day of year:",time.strftime("%j"))
print("Day of the month:",now.day)
print("Day of week:",now.strftime("%A"))