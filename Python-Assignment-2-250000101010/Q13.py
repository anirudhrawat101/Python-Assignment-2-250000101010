# Write a program to check whether a number lies between 10 and 100 using logical operators.

n = float(input("Enter a number: "))
if n >= 10 and n <= 100:
    print(n, "lies between 10 and 100")
else:
    print(n, "does not lie between 10 and 100")
