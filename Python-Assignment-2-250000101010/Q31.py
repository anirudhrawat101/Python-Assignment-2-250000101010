# Write a program to print numbers from 1 to 100 using a for loop.

for i in range(1, 101):
    print(f"{i:3}", end=" ")
    if i % 10 == 0:          # new line after every 10 numbers
        print()
