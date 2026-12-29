# Day 04 - Factorial
# https://www.geeksforgeeks.org/problems/factorial5739/1
# Example: 5! = 1 * 2 * 3 * 4 * 5 = 120

number = int(input())

if number < 0:
    print("Enter a nonnegative integer")
else:
    factorial = 1
    # For zero, the loop skips all multiplications and the result stays 1.
    for factor in range(1, number + 1):
        factorial = factorial * factor
    print(factorial)
