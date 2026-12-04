# Phase 1

# data sets
customerListMonthOne = [
    "Ali", "Ben", "Ali", "Dana", "Cara", "Ben"
]

customerListMonthTwo = [
    "Ali", "Ella", "Ben", "Frank", "Cara", "Ben"
]

bookingData = [
    ("Ali", "StationA", "Weekday", 2),
    ("Ben", "StationB", "Weekend", 1),
    ("Ali", "StationA", "Weekday", 3),
    ("Cara", "StationC", "Weekday", 2),
    ("Ella", "StationB", "Weekend", 2)
]

loyalCustomers = {"Ali", "Cara"}

#phase 2
# converting customers into sets to remove duplicates

unique_customer_lists = set(customerListMonthOne+customerListMonthTwo)
print(unique_customer_lists)



# classifying customers

# I am using set difference to see the customers that were present in one month only.

only_came_month_1 = set(customerListMonthOne) - set(customerListMonthTwo)

only_came_month_2 = set(customerListMonthTwo) - set(customerListMonthOne)

print("These people came in month 1 only =", only_came_month_1)
print("These people came in month 2 only =", only_came_month_2)

#I am using intersection to see the common customer in both months

common = set(customerListMonthOne).intersection(set(customerListMonthTwo))
print ("The list of common peole are:", common)







