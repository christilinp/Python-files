src=open("sample.txt","r")
dest=open("odd.txt","w")
n=1
for line in src:
	if n%2==1:
		dest.write(line)
	n+=1
src.close()
dest.close()

print("Odd lines copied to odd.txt:")
f=open("odd.txt","r")
print(f.read())
f.close()
