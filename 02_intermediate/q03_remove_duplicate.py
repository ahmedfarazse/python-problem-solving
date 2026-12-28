# Remove Duplicates Without Changing Order

numbers = [1, 2, 3, 2, 4, 1, 5, 3]
unique_numbers = []
for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)
    else:
        continue
print(unique_numbers)    