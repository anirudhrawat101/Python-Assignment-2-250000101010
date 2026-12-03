# Write a program to check whether a number is even or odd using a bitwise operator.

n = int(input("Enter a number: "))
if n & 1:
    print(n, "is Odd")
else:
    print(n, "is Even")
