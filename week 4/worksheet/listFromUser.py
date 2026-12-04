# GETTING LIST SIZE FROM USER

size = int(input("Enter the size of the list: "))

userList = [0] * size

# GETTING NUMBERS FROM USER

for i in range(size):
    userList[i] = int(input("Enter a number: "))

# DISPLAYING LIST IN REVERSE

for i in range(size - 1, -1, -1):
    print(userList[i])

print()

# SORTING THE LIST

userList.sort()

print("Sorted list:", userList)