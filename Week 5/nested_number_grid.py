number = 1

for i in range(5):
    for j in range(7):
        print("{0:02d}".format(number), end=" ")
        number = number + 1
    print()