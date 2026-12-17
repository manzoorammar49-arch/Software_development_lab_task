#Purpose: Uses recursion to work out powers and to add up a list of treasure values.
#Spec: calculatePower raises a base to a whole number power. recursiveTreasureSum adds up a list with an optional multiplier.
#Logic: Each function calls itself on a smaller problem until it reaches the base case, then the answers build back up.


# raises base to the power of exponent using recursion
def calculatePower(base, exponent):
    # reject bad exponents
    if type(exponent) != int:
        print("Error: exponent must be a whole number")
        return None
    if exponent < 0:
        print("Error: exponent cannot be negative")
        return None

    # base case: anything to the power 0 is 1
    if exponent == 0:
        return 1

    # base x (base to the power of one less)
    return base * calculatePower(base, exponent - 1)


# adds up the values using recursion, then applies the multiplier
def recursiveTreasureSum(values, multiplier=1):
    # base case: an empty list adds up to 0
    if len(values) == 0:
        return 0

    # first value + the sum of the rest
    return (values[0] + recursiveTreasureSum(values[1:])) * multiplier


#power tests
print("2 to the power 3:", calculatePower(2, 3))
print("5 to the power 0:", calculatePower(5, 0))
print("-3 to the power 3:", calculatePower(-3, 3))
calculatePower(2, -1)
calculatePower(2, 1.5)
print()


#treasure sum tests
stones = [10, 20, -5, 15]
print("Sum of stones:", recursiveTreasureSum(stones))
print("Sum with multiplier 2:", recursiveTreasureSum(stones, multiplier=2))
print("Empty list:", recursiveTreasureSum([]))
print("Original list:", stones)