import random
import string
RED = '\033[91m'
GREEN = '\033[92m'
BLUE = '\033[94m'
RESET = '\033[0m'
while True:
    print(BLUE,"!!! For more security the length of password should of minimum 8 characters !!!",RESET)
    try:
            length=int(input("Enter the length of the password: "))
    except ValueError:
        print(f"{RED}Invalid input. Please enter a number.{RESET}")
        continue
    def passgen():
        global length
        key=""
        cap_letters=string.ascii_uppercase
        low_letters=string.ascii_lowercase
        num=string.digits
        symbols=string.punctuation
        allch=cap_letters + low_letters + num + symbols

        password=[random.choice(cap_letters), random.choice(low_letters), random.choice(num), random.choice(symbols)]
        for _ in range(length-4):
            password.append(random.choice(allch))
        random.shuffle(password)
        key="".join(password)
        print("Generated pass: ",GREEN,key,RESET)
    passgen()
    break







