
from getpass import getpass
password = getpass("password: ")

uppercase_count = 0
digit_count = 0

for char in password:
    if char.isupper():
        uppercase_count += 1
        
    if char.isdigit():
        digit_count += 1

print(f"Uppercase letters: {uppercase_count}")
print(f"Digits: {digit_count}")