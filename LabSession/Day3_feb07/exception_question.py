
#.Handle FileNotFoundError Exception When Opening a File


import json

import json

try:
    with open("data.json", "r") as f:
        data = json.load(f)
        print(data)
        f.close

except FileNotFoundError:
    print("JSON file not found")


# write a program to handle invalid user input

user="Deepak"

try:
    u=input()
    if u!=user:
        raise ValueError("invalid user")
    else:
        print("valid user")
except ValueError as e:
    print(e)


# Generate random alphabetical character and alphabetical string using user input length and random.choice()

import random
import string

alph = string.ascii_letters

import random
import string

alph = string.ascii_letters

try:
    n = int(input("Enter length: "))

    random_character = random.choice(alph)
    print(random_character)

    m = random.randint(10, 100)
    random_string_with_random_length = ''.join(random.choice(alph) for _ in range(m))
    print(random_string_with_random_length)

    random_string_fixed_length = ''.join(random.choice(alph) for _ in range(n))
    print(random_string_fixed_length)

except ValueError:
    print("invalid number")


