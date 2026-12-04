
import calendar
from datetime import datetime

# Asking the user to enter  year of birth
while True:
    try:
        year = int(input("Enter the birth year: "))

        if year <= 0:
            print("Error: Please enter a positive year.")
            continue

        if year > 9999:
            print("Error: Please enter a year less than 10000.")
            continue

        if year < 1000:
            print("Error: Please enter a four-digit year.")
            continue

        break

    except ValueError:
        print("Error: Please enter a valid integer year.")

#asking the user to enter month of birth
while True:
    try:
        month = int(input("Enter the birth month (1-12): "))

        if month < 1 or month > 12:
            print("Error: Please enter a valid month (1-12).")
            continue

        break

    except ValueError:
        print("Error: Please enter a valid integer month.")

#asking the user to enter day of birth
while True:
    try:
        day = int(input("Enter the birth day (1-31): "))

        if day < 1 or day > 31:
            print("Error: Please enter a valid day (1-31).")
            continue

        break

    except ValueError:
        print("Error: Please enter a valid integer day.")

# Find the day they were born
dob = datetime(year, month, day)
dayName = dob.strftime("%A")

print(f"You were born on a {dayName}.")