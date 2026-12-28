# Find Missing Number

numbers = [1, 2, 3, 5, 6, 7, 8, 9, 10]

# Method 1 mathematical approach

# expected_sum = sum(range(1, 11)) # Sum of numbers from 1 to 10
# actual_sum = sum(numbers) # Sum of the given numbers
# missing_number = expected_sum - actual_sum
# print(f"The missing number is: {missing_number}")


# Method 2 loop based approach

for i in range(1, 11):
    if i not in numbers:
        print(f"The missing number is: {i}")
        break