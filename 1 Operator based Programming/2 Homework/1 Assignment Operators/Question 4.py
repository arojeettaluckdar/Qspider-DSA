# Author: Arojeet Talukdar
# Topic: Operators (Assignment Operators)
# Date: 06-10-2025
# Question No.: 4

# Question 4.a (Without Using Third Variable)
a = 10
b = 20
print("=== Before Swapping (Without Third Variable) ===")
print("A =", a)
print("B =", b)

a = a + b
b = a - b
a = a - b

print("--- After Swapping ---")
print("A =", a)
print("B =", b)
print("===============================================")

# Question 4.b (With Using Third Variable)
x = 10
y = 30
print("=== Before Swapping (Wiāth Third Variable) ===")
print("X =", x)
print("Y =", y)

temp = x
x = y
y = temp

print("--- After Swapping ---")
print("X =", x)
print("Y =", y)
print("===============================================")
