import csv

student={"Name":"Anand","Age":30,"City":"Kottayam"}

f=open("student.csv","w",newline="")
writer=csv.DictWriter(f,fieldnames=student.keys())
writer.writeheader()
writer.writerow(student)
f.close()

f=open("student.csv","r")
reader=csv.reader(f)
for row in reader:
	print(row)
f.close()
