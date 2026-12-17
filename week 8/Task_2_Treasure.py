#Purpose: This program calculates the total amount of treasure collected, taking into account any fees and multipliers.
#Spec: The function calculateTreasure takes a variable number of treasure values, an optional fee, and an optional multiplier. It sums the treasure values, applies the multiplier, subtracts the fee, and returns the final amount.
#Logic: The function uses the built-in sum function to calculate the total treasure, then applies the multiplier and subtracts the fee to determine the final amount. It handles cases where no treasure is provided by returning 0. 


#Calculator
def calculateTreasure(*treasure, fee=0, multiplier=1):
    total = sum(treasure)
    totalMultiplied = total * multiplier
    finalAmount = totalMultiplied - fee
    return finalAmount

print(calculateTreasure(10, 20, 30))
print(calculateTreasure(5, -2, 8, 4))
print(calculateTreasure())
print(calculateTreasure(10, 20, 30, fee=5))
print(calculateTreasure(10, 20, multiplier=2))
print(calculateTreasure(10, 20, fee=5, multiplier=2))