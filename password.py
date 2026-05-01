import random
import string

print("Password Generator")

try:
    length = int(input("Enter password length: "))
except:
    print("Please enter a valid number")
    exit()
    
if length <= 0:
    print("Length must be greater than 0")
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

if count <= 0:
    print("Count must be greater than 0")
    exit()

print("\n--- Generated Passwords ---\n")

for i in range(count):
    password_list = [random.choice(characters) for _ in range(length)]
    random.shuffle(password_list)
    password = "".join(password_list)
    print(f"{i+1}. {password}")
