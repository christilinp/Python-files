class Account:
	def __init__(self,name,accno,acctype,balance):
		self.name=name
		self.accno=accno
		self.acctype=acctype
		self.balance=balance

	def deposit(self,amount):
		self.balance+=amount
		print("Amount deposited. New balance:",self.balance)

	def withdraw(self,amount):
		if amount>self.balance:
			print("Insufficient balance")
		else:
			self.balance-=amount
			print("Amount withdrawn. New balance:",self.balance)

	def display(self):
		print("\nAccount Details")
		print("Name:",self.name)
		print("Account Number:",self.accno)
		print("Account Type:",self.acctype)
		print("Balance:",self.balance)

name=input("Enter the name of the depositor:")
accno=int(input("Enter the account number:"))
acctype=input("Enter the type of account:")
balance=int(input("Enter the initial balance:"))
acc=Account(name,accno,acctype,balance)

while True:
	print("\n1. Deposit\n2. Withdraw\n3. Display\n4. Exit")
	c=int(input("Enter your choice:"))
	match c:
		case 1:
			acc.deposit(int(input("Enter the amount to deposit:")))
		case 2:
			acc.withdraw(int(input("Enter the amount to withdraw:")))
		case 3:
			acc.display()
		case 4:
			print("Exiting...")
			break
		case _:
			print("Invalid Choice")
