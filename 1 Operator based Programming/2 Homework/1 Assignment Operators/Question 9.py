# Author: Arojeet Talukdar
# Topic: Operators (Assignment Operators)
# Date: 06-10-2025
# Question No.: 9

# Question 9
print("==== Reverse a 3-Digit Number Using Pure Arithmetic Operators ====")

n = 123
reverse = ((n % 10) * 100) + (((n // 10) % 10) * 10) + (n // 100)

print("Original Number:", n)
print("Reversed Number:", reverse)
print("===============================================================")
