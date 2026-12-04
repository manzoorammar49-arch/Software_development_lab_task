while True:
    # Asking the user to input two numbers
    userNum1 = float(input("Enter first number: "))
    userNum2 = float(input("Enter second number: "))

    # Error handling: check if either number is zero
    if userNum1 == 0 or userNum2 == 0:
        print("Error: One of the numbers is zero. Please enter non-zero numbers.")
        continue

    # Adding the two numbers together and printing the result
    userTotal = userNum1 + userNum2
    print(f"{userNum1} + {userNum2} = {userTotal}")

    # Asking the user if they want to go again
    yesNo = input("Do you want another go (y/n): ")

    # Breaking the loop if the user doesn't want to continue
    if yesNo.lower() == 'n':
        break
    