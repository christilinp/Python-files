sq = lambda x: print(f'Area of Square of side {x}: {x*x}')

rect = lambda l, b: print(f'Area of Rectangle of length {l} and breadth {b}: {l*b}')

tri = lambda b, h: print(f'Area of Triangle of base {b} and height {h}: {(1/2)*b*h}')

a = int(input("Enter the side of a Square: "))
sq(a)

l = int(input("\nEnter the length of the rectangle: "))
b = int(input("Enter the breadth of the rectangle: "))
rect(l, b)

b = int(input("\nEnter the base of the triangle: "))
h = int(input("Enter the height of the triangle: "))
tri(b, h)

