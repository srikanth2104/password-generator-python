import string
import secrets

def pass_gen():
    chars = string.ascii_letters + string.digits + string.punctuation
    
    while True:
        try:
            length = int(input("Enter password length to generate: "))
            if length <= 0:
                print("Length must be greater than 0")
                continue
            break

        except ValueError:
            print("Enter valid number!")

    password = ''.join(secrets.choice(chars) for _ in range(length))

    try:
        with open("passwords.txt","r") as f:
            #Below line counts existing passwords without loading entire file into memory
            count = sum(1 for _ in f) + 1 # (or) count = len(f.readlines()) + 1    
    except FileNotFoundError:
        count = 1

    try:
        with open("passwords.txt","a") as f:
            f.write(f"{count}. {password}\n")
        print(f"Generated Password: {password}")
        print("Passwords saved successfully.")

    except OSError as e:
        print(f"Generated Password: {password}")
        print(f"Error saving password: {e}")


while True:
    pass_gen()

    again = input("Do you want to generate again? (Y/n): ").lower()

    if again not in ["y","yes"]:
        print("Thank you")
        print("Have a nice day!")
        break
