def prime(n, f, i):
    while i < n:
        if n % i == 0:
            f = False
            break
        i += 1
    return f

n = int(input("Enter the limit: "))
print("Prime Numbers are:")

for i in range(n + 1):
    if i < 2:
        continue
    else:
        if prime(i, True, 2):
            print(i)

