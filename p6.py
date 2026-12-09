import csv

f=open("data.csv","r")
reader=csv.DictReader(f)
for row in reader:
	print(row["Name"],row["City"])
f.close()
