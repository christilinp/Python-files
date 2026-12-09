def sum(a, b):
    return a + b

def dif(a, b):
    return a - b

def prod(a, b):
    return a * b

def div(a, b):
    if b == 0:
        print("Error! Division by Zero")
    else:
        return a / b

def value():
    a = int(input("Enter First number: "))
    b = int(input("Enter Second number: "))
    return a, b

while (1):
    print("1. Sum\n2. Difference\n3. Product\n4. Division\n5. Exit")
    c = int(input("Enter your choice: "))

    match c:
        case 1:
            a, b = value()
            s = sum(a, b)
            print("Sum:", s)

        case 2:
            a, b = value()
            d = dif(a, b)
            print("Difference:", d)

        case 3:
            a, b = value()
            p = prod(a, b)
            print("Product:", p)

        case 4:
            a, b = value()
            d = div(a, b)
            print("Division:", d)

        case 5:
            print("Exiting...")
            break

        case _:
            print("Invalid Choice")

