#Purpose: This program prints the first letter of each day of the week in capital letters.
#Spec: Print the first letter of each day of the week in capital letters. prints (S, M, T, W, T, F, S one per line)
#Logic: A for loop is used to iterate through the list of days of the week and print the first letter of each day in capital letters, using 2 indexes one picks the day other the letter of the day.

# FIRST LETTER OF EACH WEEKDAY

weekdays = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

for i in range(len(weekdays)):
    print(weekdays[i][0].upper())