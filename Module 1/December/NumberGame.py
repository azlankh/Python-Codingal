import random

playing = True
number = random.randint(1, 10)
print("I have selected a random number from 1 to 10.")
print("You will have to guess it")
print("The game will end when you get the lucky number.")

while playing:
    guess = int(input("Your guess is "))
    if number == guess:
        print("WoW! You guessed it correct!")
        print("The secret number was", number)
        break
    else:
        print("Oh...Your guess is wrong.")
        print("Try again")