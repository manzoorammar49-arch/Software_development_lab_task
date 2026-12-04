# DRAW A SIMPLE CIRCLE

import math

radius = int(input("Enter the radius: "))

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