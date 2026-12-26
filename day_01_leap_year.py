# Day 01 - Leap Year
# https://www.geeksforgeeks.org/problems/leap-year0943/1
# Check 400 before 100 because 2000 is a leap year but 1900 is not.
# Examples: 2024 -> true, 2025 -> false

year = int(input())

if year % 400 == 0:
    print("true")
elif year % 100 == 0:
    print("false")
elif year % 4 == 0:
    print("true")
else:
    print("false")
