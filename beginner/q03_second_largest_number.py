# Find the Second Largest Number

numbers = [10, 5, 20, 8, 20, 15]
largest = numbers[0]
second_largest = None
i = 1
while i < len(numbers):
    if largest < numbers[i]:
        second_largest = largest
        largest = numbers[i]
    elif largest > numbers[i]:
        if second_largest is None or second_largest < numbers[i]:
            second_largest = numbers[i]
    i += 1
print ("The second largest number is: ", second_largest)
print ("The largest number is: ", largest)