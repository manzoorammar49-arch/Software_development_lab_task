# DAYS THAT START WITH S OR T

weekdays = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

for i in range(len(weekdays)):

    dayString = weekdays[i]

    if dayString[0] == "S" or dayString[0] == "T":
        print(dayString)