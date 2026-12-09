from palindrome import is_palindrome as p

s=input("Enter a string:")
longest=""

if p(s):
	print(f'{s} is Plaindrome')

for i in range(len(s)):
	for j in range(i+1,len(s)+1):
		sub=s[i:j]
		if p(sub) and len(sub)>len(longest):
			longest=sub
print("Longest palindromic substring:",longest)
