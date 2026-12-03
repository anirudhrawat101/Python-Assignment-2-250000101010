# Write a program to demonstrate the difference between / and // operators.

a, b = 17, 5
print(f"{a} / {b}  = {a / b}   (true division, always float)")
print(f"{a} // {b} = {a // b}   (floor division)")
print(f"17.0 // 5 = {17.0 // 5}  (floor division with float gives float)")
