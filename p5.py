import graphics.rectangle
from graphics import circle
from graphics.graphics3d import cuboid as cb
from graphics.graphics3d import *

l = int(input("Enter the length of the rectangle:"))
b = int(input("Enter the breadth of the rectangle:"))
print("Rectangle Area:", graphics.rectangle.area(l, b))
print("Rectangle Perimeter:", graphics.rectangle.perimeter(l, b))

r = int(input("\nEnter the radius of the circle:"))
print("Circle Area:", circle.area(r))
print("Circle Perimeter:", circle.perimeter(r))

l = int(input("\nEnter the length of the cuboid:"))
b = int(input("Enter the breadth of the cuboid:"))
h = int(input("Enter the height of the cuboid:"))
print("Cuboid Area:", cb.area(l, b, h))
print("Cuboid Perimeter:", cb.perimeter(l, b, h))

r = int(input("\nEnter the radius of the sphere:"))
print("Sphere Area:", sphere.area(r))
print("Sphere Perimeter:", sphere.perimeter(r))