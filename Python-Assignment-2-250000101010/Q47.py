# Write a program to demonstrate the use of the pass statement inside a loop.

for i in range(1, 6):
    if i == 3:
        pass      # placeholder: does nothing, loop continues
    else:
        print("Processing", i)
print("Loop finished")
