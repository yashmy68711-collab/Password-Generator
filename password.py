import random
import string

print("Password Generator")

try:
    length = int(input("Enter password length: "))
except:
    print("Please enter a valid number")
    exit()

use_numbers = input("Include numbers? (y/n): ")
use_symbols = input("Include symbols? (y/n): ")

characters = string.ascii_letters

if use_numbers.lower() == "y":
    characters += string.digits

if use_symbols.lower() == "y":
    characters += string.punctuation

try:
    count = int(input("How many passwords to generate: "))
except:
    print("Please enter a valid number")
    exit()

print("\nGenerated Passwords:\n")

for i in range(count):
    password = ""
    for j in range(length):
        password += random.choice(characters)
    print(f"{i+1}. {password}")
