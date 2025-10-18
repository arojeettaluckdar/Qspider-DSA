# Author: Arojeet Talukdar
# Topic: Operators (Assignment Operators)
# Date: 06-10-2025
# Question No.: 5

# Question 5.a
# Swapping Program Without Using 4th Variable
print("======= Swapping Without Using 4th Variable =======")
a = 10
b = 20
c = 30
print("---- Before Swapping Values ----")
print("A:", a)
print("B:", b)
print("C:", c)

# Swapping values: a → b, b → c, c → a (cyclic rotation)
a = a + b + c
b = a - (b + c)
c = a - (b + c)
a = a - (b + c)

print("---- After Swapping Values ----")
print("A:", a)
print("B:", b)
print("C:", c)

# Question 5.b
# Swapping Program With Using 4th Variable
print("======= Swapping With Using 4th Variable =======")
x = 10
y = 20
z = 30
print("---- Before Swapping Values ----")
print("X:", x)
print("Y:", y)
print("Z:", z)

temp = x
x = y
y = z
z = temp

print("---- After Swapping Values ----")
print("X:", x)
print("Y:", y)
print("Z:", z)
print("===============================================")
