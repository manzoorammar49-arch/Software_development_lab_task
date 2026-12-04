# Instead of using the attempts variable, we can use the counting variable in the for loop itself to track the attempts. This change will also involve counting backward.
for i in range(3, 0, -1):
    password = "jo£ki11burn"

    passwordInput = input("Please enter your password: ")

    if passwordInput == password:
        print("Correct password!")
        break
    else:
        print("Incorrect password. Attempts left:", i - 1)