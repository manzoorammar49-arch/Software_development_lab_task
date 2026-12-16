#Purpose: This program prints out a grid of numbers from 1 to 35 in a 5x7 format.
#Spec: The program should print out the numbers from 1 to 35 in a grid format, with 5 rows and 7 columns. 
#logic: A nested for loop is used to iterate through the rows and columns of the grid. The outer loop controls the number of rows, while the inner loop controls the number of columns. The numbers are formatted to be two digits wide, with leading zeros for single-digit numbers.

number = 1

for i in range(5):
    for j in range(7):
        print("{0:02d}".format(number), end=" ")
        number = number + 1
    print()