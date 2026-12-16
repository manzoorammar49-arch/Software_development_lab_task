#Purpose: This program draws a simple circle based on the radius provided by the user.
#Spec: The program should prompt the user for the radius of the circle, then draw a circle using 'X' characters, with the circle centered in the output.
#logic: A for loop is used to iterate through the range of -radius to radius, calculating the number of 'X' characters needed for each line based on the circle equation. The appropriate number of spaces is printed before the 'X' characters to center the circle in the output.


# DRAW A SIMPLE CIRCLE

import math
while True:
    try:
        radius = int(input("Enter the radius: "))
        if radius > 0:
            break
        print("Please enter a number above 0.")
    except ValueError:
        print("That's not a number, try again.")


for L in range(-radius, radius + 1):

    numberOfX = math.ceil(2 * math.sqrt(radius ** 2 - L ** 2))

    spaces = radius - numberOfX // 2
    if spaces < 0:
        spaces = 0

    for i in range(spaces):
        print(" ", end="")

    for i in range(numberOfX):
        print("X", end="")

    print()