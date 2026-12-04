#asking the user to enter a year
year = int (input("Enter a year: "))
while (True):

    #validating the year entered is a positive number
    if year < 0:
        print("Error: Please enter a positive year.")
        continue                
    #validation the number is less than 10000
    if year > 9999:
        print("Error: Please enter a year less than 10000.")
        continue    
    #validating the year is a integer
    if not isinstance(year, int):
        print("Error: Please enter a valid integer year.")
        continue
    #validation the year is a four digit number
    if year < 1000 or year > 9999:
        print("Error: Please enter a four-digit year.")
        continue


