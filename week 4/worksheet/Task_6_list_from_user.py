#Purpose: This program takes a list of numbers from the user and displays the list in reverse order, then sorts the list and displays it.
#Spec: The program should prompt the user for the size of the list, then prompt the user for each number in the list. The program should then display the list in reverse order, sort the list, and display the sorted list.
#Logic: A while loop is used to prompt the user for the size of the list, then a for loop is used to prompt the user for each number in the list. Another for loop is used to display the list in reverse order, then the sort() method is used to sort the list and display it.

# GETTING LIST SIZE FROM USER

while True:
    try:
        size = int(input("Enter the size of the list: "))
        if size > 0:
            break
        print("Please enter a number above 0.")
    except ValueError:
        print("That's not a number, try again.")

userList = [0] * size

# GETTING NUMBERS FROM USER

for i in range(size):
    while True:
        try:
            userList[i] = int(input(f"Enter number {i + 1}: "))
            break
        except ValueError:
            print("That's not a number, try again.")



# DISPLAYING LIST IN REVERSE

for i in range(size - 1, -1, -1):
    print(userList[i])

print()

# SORTING THE LIST

userList.sort()

print("Sorted list:", userList)