def fib(n, a, b):
    if n > 0:
        print(a)
        fib(n - 1, b, a + b)

n = int(input("Enter the limit: "))
fib(n, 0, 1)

