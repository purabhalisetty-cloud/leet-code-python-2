# Day 05 - Inverted Triangle
# https://www.geeksforgeeks.org/problems/inverted-right-angletriangle-1605691171--104349/1
rows = int(input())

for stars in range(rows, 0, -1):
    print("*" * stars)
