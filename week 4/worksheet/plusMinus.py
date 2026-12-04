# PLUS MINUS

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

    arr = [1, 1, 0, -1, -1]

    plusMinus(arr)