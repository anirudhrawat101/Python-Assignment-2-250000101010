# Write a program to calculate the sum of the digits of a two-digit number.

n = int(input("Enter a two-digit number: "))
total = n // 10 + n % 10
print("Sum of digits =", total)
