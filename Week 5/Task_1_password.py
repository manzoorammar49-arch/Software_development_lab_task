#Purpose: A passowrd login that gives the user 3 attempts to enter the correct password before locking them out.
#Spec: The program should prompt the user for a password, and if the password is correct, it should print a success message. If the password is incorrect, it should decrement the number of attempts left and print an error message. If the user runs out of attempts, it should print a lockout message.
#logic: A for loop gives the user 3 attempts to enter the correct password. An if statement checks if the entered password matches the correct password. If it does, a success message is printed and the loop breaks. If it doesn't, the number of attempts left is decremented and an error message is printed. If the user runs out of attempts, a lockout message is printed.

attempts = 3

for i in range(3):
    password = "password123"

    passwordInput = input("Please enter your password: ")

    if passwordInput == password:
        print("You have successfully logged in.")
        break
    else:
        attempts = attempts - 1
        if attempts == 0:
            print("Incorrect password. Your locked out,please contact your administrator.")
        else:
            print("Incorrect password. Attempts left:", attempts)