def sum(*args):
    """Sum of variable length integers"""
    total = 0

    for i in args:
        total += i

    return total

n = int(input("Enter the number of integers:"))
numbers = []

for i in range(n):
    numbers.append(int(input("Enter the number:")))

print(f'{sum.__doc__}: {sum(*numbers)}')

