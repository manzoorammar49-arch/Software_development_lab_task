# purpose: This program calculates the ratios of positive, negative, and zero numbers in a list.
# spec: The program should output the ratios of positive, negative, and zero numbers in the list, formatted to six decimal places.
# logic: A for loop is used to iterate through the list of numbers and count the number of positive, negative, and zero numbers. The ratios are then calculated by dividing each count by the total number of elements in the list. The ratios are printed with six decimal places.

# PLUS MINUS\\
def plusMinus(arr):

    positive = 0
    negative = 0
    zero = 0

    # COUNTING POSITIVE NEGATIVE AND ZERO NUMBERS

    for number in arr:

        if number > 0:
            positive = positive + 1

        elif number < 0:
            negative = negative + 1

        else:
            zero = zero + 1

    # CALCULATING THE RATIOS

    total = len(arr)

    print("{:.6f}".format(positive / total))
    print("{:.6f}".format(negative / total))
    print("{:.6f}".format(zero / total))


if __name__ == '__main__':

    while True:
        try:
            n = int(input("Enter the size of the list: "))
            if 1 <= n <= 100:
                break
            print("Please enter a number between 1 and 100.")
        except ValueError:
            print("That's not a number, try again.")

    while True:
        try:
            arr = [int(x) for x in input("Enter the numbers separated by spaces: ").split()]
            if len(arr) == n:
                break
            print(f"Please enter exactly {n} numbers.")
        except ValueError:
            print("Please enter valid integers.")

    plusMinus(arr)