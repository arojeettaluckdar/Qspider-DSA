# Author: Arojeet Talukdar
# Topic: Operators (Assignment Operators)
# Date: 06-10-2025
# Question No.: 8

# Question 8
# Find the last digit of a number without using % operator
n = 12345
print("======= Find Last Digit Without Using % =======")

# Method: Use integer division and multiplication
last_digit = n - (n // 10) * 10

print("Number =", n)
print("Last Digit =", last_digit)
print("===============================================")
