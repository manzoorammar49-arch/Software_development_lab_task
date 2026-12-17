#Purpose: A Gold coin analysis program that calculates total value, count, maximum, minimum, and average of the coins provided.
#Spec: The function analyse_Gold takes a variable number of coin values and an optional multiplier.
#Logic: The function first adjusts the coin values based on the multiplier, then calculates the total value, count, maximum, minimum, and average of the adjusted coins. It handles cases where no coins are provided by returning zeros and None for max and min.

def analyse_Gold(*coins,multiplier=1):
    adjusted_coins = [coin * multiplier for coin in coins]
    if len(adjusted_coins) == 0:
        return 0,0,None,None,0

    total_value = sum(adjusted_coins)
    count =len(adjusted_coins)
    max_value = max(adjusted_coins)
    min_value = min(adjusted_coins)
    average_value = total_value / count 

    return total_value, count , max_value, min_value, average_value


#normal coins
total_value, count, max_value, min_value, average = analyse_Gold(10, 20, 30, 40)
print("Total value:", total_value)
print("Number of coins:", count)
print("Highest coin:", max_value)
print("Lowest coin:", min_value)
print("Average coin:", average)
print()


# coins with multiplier
total_value, count, max_value, min_value, average = analyse_Gold(10, 20, 30, 40, multiplier=2)
print("Total with multiplier 2:", total_value)
print("Highest coin with multiplier 2:", max_value)
print()


#no coins
total_value, count, max_value, min_value, average = analyse_Gold()
print(" No coins:", total_value, count, max_value, min_value, average)