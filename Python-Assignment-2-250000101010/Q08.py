# Write a program to swap two numbers using arithmetic operators.

a, b = 15, 40
print("Before swap: a =", a, "b =", b)
a = a + b
b = a - b
a = a - b
print("After swap : a =", a, "b =", b)
