#purpose: sorting and filtering treasures based on name, value, and quantity
#Spec: A list fo treasure each with a name, value, and quantity. The program sorts the treasures alphabetically by name, by value in descending order, filters treasures with value greater than 100, calculates total value for each treasure, and sorts by total value.
#Loagic: Does all the above using sorted, filter, and map functions with lambda expressions.


#treasure records,name value and quantity

treasures = [
    ("Ruby", 120, 3),
    ("Emerald", 80, 5),
    ("Diamond", 300, 1),
    ("Sapphire", 150, 2),
    ("Pearl", 60, 8)
]

# 1 alhabetically sorted 
byName = sorted(treasures, key=lambda t: t[0])
print("By name:", byName)

# 2 sorted by value
byValue = sorted(treasures, key=lambda t: t[1], reverse=True)
print("By value:", byValue)

# 3 filtered by value greater than 100
filteredByValue = list(filter(lambda t: t[1] > 100, treasures))
print("Filtered by value over 100:", filteredByValue)

# 4 total value of each treasure
totals = list(map(lambda t: (t[0], t[1] * t[2]), treasures))
print("Total values:", totals)

# 5 sorted by total value highest to lowest
byTotalValue = sorted(totals, key=lambda t: t[1], reverse=True)
print("By total value:", byTotalValue)

# 7 to show the original list of treasures remain unchanged
print("Original:", treasures)