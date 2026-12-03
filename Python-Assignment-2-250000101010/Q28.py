# Write a program to check whether a character is a vowel or consonant.

ch = input("Enter a character: ").lower()
if len(ch) != 1 or not ch.isalpha():
    print("Please enter a single alphabet")
elif ch in "aeiou":
    print(ch, "is a Vowel")
else:
    print(ch, "is a Consonant")
