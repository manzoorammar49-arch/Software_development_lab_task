attempts = 3

for i in range(3):
    password = "jo£ki11burn"

    passwordInput = input("Please enter your password: ")

    if passwordInput == password:
        print("Correct password!")
        break
    else:
        attempts = attempts - 1
        print("Incorrect password. Attempts left:", attempts)