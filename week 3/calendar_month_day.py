
import calendar
from datetime import datetime

# Asking the user to enter a year
while True:
    try:
        year = int(input("Enter a year: "))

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

# Loop through each month
for month in range(1, 13):

    # Get the month name
    monthName = datetime(year, month, 1).strftime("%B")
    print(monthName)

    # Find the number of days in the month
    numberDays = calendar.monthrange(year, month)[1]

    # Loop through each day in the month
    for day in range(1, numberDays + 1):

        # Get the short name of the weekday
        shortDayName = datetime(year, month, day).strftime("%a")

        # Display the weekday and day number
        print(f"{shortDayName} {day}", end="")

        # Add a comma and space between days
        if day < numberDays:
            print(", ", end="")

    # Move to the next line after each month
    print("\n")
