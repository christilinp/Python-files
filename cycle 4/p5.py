power = lambda x: print(f'2^{x} : {2**x}')

n = int(input("Enter the limit:"))
print("Powers of 2:")

for i in range(n + 1):
    power(i)

