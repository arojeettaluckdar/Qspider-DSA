# Author: Arojeet Talukdar
# Topic: Operators (Assignment Operators)
# Date: 06-10-2025
# Question No.: 2

# Question 2
# Program to extract each digit of a number using modulus and floor division
n = 5783

print(n % 10)            # Units place (last digit)
print((n // 10) % 10)    # Tens place
print((n // 100) % 10)   # Hundreds place
print((n // 1000) % 10)  # Thousands place
