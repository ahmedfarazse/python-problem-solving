# Anagram Checker

str1 = "listen"
str2 = "silent"

for char in str1:
    if char not in str2:
        print(f"{str1} and {str2} are not anagrams.")
        break

else:
    print(f"{str1} and {str2} are anagrams.")

