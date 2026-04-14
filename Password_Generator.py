import random
import string

def generate_password(length=10,upper_class=True,numbers=True,special_char=True):
    
    character=string.ascii_lowercase
    if upper_class:
        character+=string.ascii_uppercase
    if numbers:
        character+=string.digits
    if special_char:
        character+=string.punctuation
    if not character:
        raise ValueError("There is no character in the password")
    password=(''.join(random.choice(character)for _ in range(length)))
    return password


if __name__=="__main__":
    length=int(input("Enter the length of the password: "))
    upperclass=input("Add upperclass?(y/n): ").lower()=='y'
    specialChar=input("Add special_char?(y/n): ").lower()=='y'
    numbers=input("Add numbers?(y/n): ").lower()=='y'

    password=generate_password(length,upperclass,numbers,specialChar)
    print(password)


