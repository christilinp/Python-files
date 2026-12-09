n = int(input("Enter the limit:"))
sum = 0

for i in range(1, n + 1):
    j = i
    fact = 1

    while j > 0:
        fact *= j
        j -= 1

    sum += (i ** i) / fact

print("Sum the series:", sum)

