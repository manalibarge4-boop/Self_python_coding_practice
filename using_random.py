import random

secret_number = random.randint(1, 10)
guess = 0

print("I'm thinking of a number from 1 to 10.")

while guess != secret_number:
    guess = int(input("Your guess: "))

    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print("You got it!")