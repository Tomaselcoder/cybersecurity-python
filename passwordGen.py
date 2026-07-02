# Author: Tomas Mendez

import random
import string

password = ""
psw_length = int(input("How many characters do you want the password to be?"))

if psw_length <= 0:
    print("length must be greater than 0")
else:
    characters = string.ascii_letters + string.digits + string.punctuation

    for i in range(psw_length):
        password += random.choice(characters)
    print(f"\n Generated psw: {password}")
