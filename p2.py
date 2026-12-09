class Publisher:
	def __init__(self,pid,pname):
		self.pid=pid
		self.pname=pname

	def display(self):
		print("Publisher ID:",self.pid)
		print("Publisher Name:",self.pname)

class Book(Publisher):
	def __init__(self,pid,pname,title,author):
		super().__init__(pid,pname)
		self.title=title
		self.author=author

	def display(self):
		super().display()
		print("Title:",self.title)
		print("Author:",self.author)

class Python(Book):
	def __init__(self,pid,pname,title,author,price,pages):
		super().__init__(pid,pname,title,author)
		self.price=price
		self.pages=pages

	def display(self):
		super().display()
		print("Price:",self.price)
		print("Number of Pages:",self.pages)

pid=int(input("Enter the publisher id:"))
pname=input("Enter the publisher name:")
title=input("Enter the title of the book:")
author=input("Enter the author:")
price=int(input("Enter the price:"))
pages=int(input("Enter the number of pages:"))

book=Python(pid,pname,title,author,price,pages)
print("\nPython Book Details")
book.display()
