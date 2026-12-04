#  simple 10 X
for i in range(10):
    print("X", end="")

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