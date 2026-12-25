# Even and Odd Counter

numbers = [12, 7, 9, 20, 33, 44, 51, 60]
i = 0;
evencount = 0; 
evensum = 0;
oddcount = 0;
oddsum = 0;

while i < len(numbers):

    # find even number
    if numbers[i] % 2 == 0:
        evencount +=1;  # count even number
        evensum = evensum + numbers[i]; # sum of even number
    
    # find odd number
    elif numbers[i] % 2 != 0:
        oddcount +=1; # count odd number
        oddsum = oddsum + numbers[i]; # sum of odd number
    
    i += 1;

print("Even Count: ", evencount);
print("Odd Count: ", oddcount);
print("Even Sum: ", evensum);
print("Odd Sum: ", oddsum);