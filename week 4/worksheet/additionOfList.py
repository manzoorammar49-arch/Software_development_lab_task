# SUM OF ALL LIST ELEMENTS

numbers = [1, 3, 4, 6, 7, 8, 19, 2, 4, 6, 7, 8, 13, 17, 11]

sum = 0

for i in range(len(numbers)):
    sum = sum + numbers[i]

print("The sum of your array elements is:", sum)