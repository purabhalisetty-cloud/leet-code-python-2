# Day 06 - Second Largest
# https://www.geeksforgeeks.org/problems/second-largest3735/1
# Enter numbers separated by spaces. Example: 9 3 9 4 gives 4.

numbers = input().split()
largest = None
second_largest = None

for item in numbers:
    number = int(item)
    if largest is None or number > largest:
        second_largest = largest
        largest = number
    elif number < largest:
        if second_largest is None or number > second_largest:
            second_largest = number

if second_largest is None:
    print(-1)
else:
    print(second_largest)
