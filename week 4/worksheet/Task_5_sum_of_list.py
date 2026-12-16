# Purpose: This program calculates the sum of all elements in a list.
# Spec: The program should output the sum of all elements in the list,by adding them (116)
# Logic: A for loop is used to iterate through the list of numbers and add each element to a total variable. The final total is then printed.

# Total OF ALL LIST ELEMENTS

numbers = [1, 3, 4, 6, 7, 8, 19, 2, 4, 6, 7, 8, 13, 17, 11]

total= 0

for i in range(len(numbers)):
    total = total + numbers[i]

print("The sum of your array elements is:", total)