# Palindrome Checker

name = input("Enter name: ")
i = len(name) - 1
reversed_name = ""
while i >= 0:
    reversed_name = reversed_name + name[i]
    i -= 1
if name == reversed_name:
    print("The name is a palindrome.")
else:
    print("The name is not a palindrome.")