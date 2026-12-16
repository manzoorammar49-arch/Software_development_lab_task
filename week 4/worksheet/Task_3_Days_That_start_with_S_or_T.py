#Purpose: This program prints the days of the week that start with S or T
#Spec: Print the days of the week that start with S or T (Sunday, Tuesday, Thursday, Saturday)
#logic: A for loop is used to iterate through the list of days of the week and an if statement is used to check if the first letter of each day is S or T. If it is, the day is printed.

# DAYS THAT START WITH S OR T

weekdays = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

for i in range(len(weekdays)):

    dayString = weekdays[i]

    if dayString[0] == "S" or dayString[0] == "T":
        print(dayString)