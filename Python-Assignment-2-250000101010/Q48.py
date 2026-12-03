# Write a program to demonstrate the else clause of a for loop.

# else runs only when the loop finishes without break
for i in range(1, 6):
    print(i, end=" ")
else:
    print("\nfor loop completed normally")

for i in range(1, 6):
    if i == 3:
        break
else:
    print("This will not be printed because of break")
