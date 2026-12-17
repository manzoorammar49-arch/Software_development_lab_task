#Purpose: A crystal mine that gives out crystal values one at a time.
#Spec: The function crystalSequence takes a count, an optional start, step and condition.
#Logic: yield gives out one value at a time until the count is reached. Negative counts and a step of 0 are rejected.

def crystalSequence(count, start=1, step=2, condition=None):
    if count < 0:
        print("Error: count cannot be negative")
        return
    if step == 0:
        print("Error: step cannot be 0")
        return

    value = start
    produced = 0
    while produced < count:
        if condition is None or condition(value):
            yield value
            produced = produced + 1
        value = value + step


#normal crystals
print("5 crystals:", list(crystalSequence(5)))

#counting down
print("Counting down:", list(crystalSequence(4, start=10, step=-3)))

#multiples of 3 only
print("Multiples of 3:", list(crystalSequence(4, start=1, step=1, condition=lambda x: x % 3 == 0)))

#zero crystals
print("Zero crystals:", list(crystalSequence(0)))

#one at a time
mine = crystalSequence(3)
print("First crystal:", next(mine))
print("Second crystal:", next(mine))
print()

#bad values
list(crystalSequence(-1))
list(crystalSequence(3, step=0))