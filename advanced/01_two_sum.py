# Two Sum Problem

numbers = [2, 7, 11, 15, 3, 6]
target = 9

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print(f"Indices of the two numbers are: {i} and {j}")
            break


    