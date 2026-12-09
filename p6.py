multiple = lambda x: print(x) if x % 3 == 0 else False

n = int(input("Enter the limit:"))
print("Multiples of 3:")

for i in range(1, n + 1):
    multiple(i)

