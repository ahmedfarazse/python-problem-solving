# Reverse a String Without Built-in Methods

name = input("Enter your name: ")
i = len(name) - 1
reversed_name = ""
while i>= 0:
    reversed_name = reversed_name + name[i]
    i -= 1
print("Reversed Name: ", reversed_name)

