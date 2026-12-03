# Write a program to print all even numbers between 1 and 100.

count = 0
for i in range(2, 101, 2):
    print(f"{i:3}", end=" ")
    count += 1
    if count % 10 == 0:      # new line after every 10 numbers
        print()
