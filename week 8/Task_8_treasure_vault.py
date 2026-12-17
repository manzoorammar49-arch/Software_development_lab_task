#Purpose: A treasure vault that processes treasure values and gives a full report.
#Spec: The function treasureVault takes any number of treasures, an optional minimum, tax, multiplier, sort direction and condition.
#Logic: Treasures below the minimum or failing the condition are skipped. The rest are multiplied, taxed and sorted. Digits are counted with recursion.

def countDigits(number):
    number = abs(int(number))
    if number < 10:
        return 1
    return 1 + countDigits(number // 10)


def countTreasureDigits(values):
    totalDigits = 0
    for value in values:
        totalDigits = totalDigits + countDigits(value)
    return totalDigits


def treasureVault(*treasures, minimum=0, tax=0, multiplier=1, descending=False, condition=None):
    if tax < 0 or tax > 100:
        print("Error: tax must be between 0 and 100")
        return None
    if multiplier < 0:
        print("Error: multiplier cannot be negative")
        return None

    processed = []
    for treasure in treasures:
        if treasure < minimum:
            continue
        if condition is not None and not condition(treasure):
            continue
        value = treasure * multiplier
        value = value - (value * tax / 100)
        processed.append(value)

    if len(processed) == 0:
        return [], 0, 0, 0, None, 0

    processed = sorted(processed, reverse=descending)
    total = sum(processed)
    count = len(processed)
    average = total / count
    highest = max(processed)
    digits = countTreasureDigits(processed)

    return processed, total, count, average, highest, digits


#all treasures qualify
processed, total, count, average, highest, digits = treasureVault(50, 20, 30)
print("All qualify:", processed)
print("Total:", total, "Count:", count, "Average:", average, "Highest:", highest, "Digits:", digits)
print()

#only some qualify
processed, total, count, average, highest, digits = treasureVault(5, 150, 40, 300, 75, minimum=30, tax=10, multiplier=2, descending=True, condition=lambda t: t % 2 == 0)
print("Some qualify:", processed)
print("Total:", total, "Count:", count, "Average:", average, "Highest:", highest, "Digits:", digits)
print()

#no treasures qualify
processed, total, count, average, highest, digits = treasureVault(5, 10, 15, minimum=100)
print("None qualify:", processed)
print("Total:", total, "Count:", count, "Average:", average, "Highest:", highest, "Digits:", digits)
print()

#bad values
treasureVault(10, 20, tax=150)
treasureVault(10, 20, multiplier=-1)