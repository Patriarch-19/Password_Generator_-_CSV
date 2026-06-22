import random
import string

# def PasswordGenerator(length=8):
#     characters = string.ascii_letters # contains both lowercase and uppercase letters
#     password = ''.join(random.choice(characters) for _ in range(length))
#     return password

# passkey = ("Random Password:", PasswordGenerator(2))
# print(passkey)

print("==== PASSWORD GENERATOR ====")

gen = int(input("How many passwords would you like? "))
pass_gen = int(input("How many characters would you like for your password? "))

characters = string.ascii_letters + string.digits + string.punctuation

for i in range(gen):
    password = []
    
    for ran in range(pass_gen):
        password.append(random.choice(characters))
    
    print(f"Password {i + 1}: \n{"".join(password)}")