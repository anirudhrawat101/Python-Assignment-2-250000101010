# Write a program to assign grades based on student marks using if-elif-else.

marks = float(input("Enter marks (0-100): "))
if marks > 100 or marks < 0:
    print("Invalid marks")
elif marks >= 90:
    print("Grade: A+")
elif marks >= 80:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 50:
    print("Grade: D")
else:
    print("Grade: F (Fail)")
