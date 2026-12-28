# Day 03 - Greatest of Three Numbers
# https://www.geeksforgeeks.org/problems/greatest-of-three-numbers2520/1
# Enter one integer per line. For example, 4, 9 and 6 give 9.

first = int(input())
second = int(input())
third = int(input())

greatest = first

if second > greatest:
    greatest = second

if third > greatest:
    greatest = third

print(greatest)
