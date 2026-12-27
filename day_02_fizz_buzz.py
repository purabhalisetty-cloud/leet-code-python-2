# Day 02 - Fizz Buzz
# https://www.geeksforgeeks.org/problems/the-fizzbuzz-program/1
# Multiples of 15 are divisible by both 3 and 5. Check them first.

n = int(input())

if n % 15 == 0:
    print("FizzBuzz")
elif n % 3 == 0:
    print("Fizz")
elif n % 5 == 0:
    print("Buzz")
else:
    print(n)
