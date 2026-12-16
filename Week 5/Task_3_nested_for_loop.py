#Purpose: This program prints out different shapes using nested for loops.
#Spec: The program should print out a simple 10 X, 10 x in a row with 20 rows, 10 high and 5 wide, an L shape, and a T shape.
#logic: Nested for loops are used to print out the different shapes. The outer loop controls the number of rows, while the inner loop controls the number of columns. The appropriate number of spaces is printed before the 'X' characters to center the shapes in the output.


#  simple 10 X
for i in range(10):
    print("X", end="")
print()
# 10 x in a row with 20 rows
for i in range(10):
    for j in range(20):
        print("X", end="")
print()
# 10 high and 5 wide
for i in range(10):
    for j in range(5):
        print("X", end="")
print()
# THE L SHAPE
# First box: 10 high and 5 wide
for i in range(10):
    for j in range(5):
        print("X", end="")
    print()

# Second box: 4 high and 15 wide
for i in range(4):
    for j in range(15):
        print("X", end="")
    print()
print()

# T shape
# Top of T
for i in range(4):
    for j in range(15):
        print("X", end="")
    print()

# Bottom of T
for i in range(10):
    print("     ", end="")
    for j in range(5):
        print("X", end="")
    print()