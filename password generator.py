# Password Generator

import random

print("================================")
print("     PASSWORD GENERATOR")
print("================================")

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
'''symbols = "!@#$%^&*()_+=?"'''

all_characters = letters + numbers

length = int(input("Enter password length: "))

password = ""

for i in range(length):
    random_character = random.choice(all_characters)
    password = password + random_character

print("\nGenerated Password:")
print(password)

print("\nPassword Strength:")

if length <= 5:
    print("Weak Password")
elif length <= 10:
    print("Medium Password")
else:
    print("Strong Password")

print("================================")
