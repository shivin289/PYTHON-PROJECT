import random
import string

print("Simple Password Generator")

letters = string.ascii_letters
digits = string.digits
symbols = "@#$%&*"
all_characters = letters + digits + symbols

while True:
    length = int(input("Enter the length of the password: "))

    password = ""
    for i in range(length):
        password += random.choice(all_characters)

    print("Your generated password is:", password)

    again = input("Do you want to generate another password? (y/n): ").lower()
    if again != "y":
        print("Goodbye!")
        break
