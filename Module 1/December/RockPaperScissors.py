import random

while True:
    user = input("Enter a choice: (rock, paper or scissors in lower case)")
    choices = ["rock", "paper", "scissors"]
    computer = random.choice(choices)
    print("You chose", user,"and the computer chose", computer)
    if user == computer:
        print("Both player chose ", user,". TIE!")
    elif user == "rock":
        if computer == "scissors":
            print("Rock smashes Scissors! You Won!")
        else:
            print("Paper covers Rock! You Lost!")
    elif user == "paper":
        if computer == "rock":
            print("Paper covers Rock! You Win!")
        else:
            print("Scissors cut Paper! You Lost!")
    elif user == "scissors":
        if computer == "paper":
            print("Scissors cut Paper! You Win!")
        else:
            print("Rock smashes Paper! You lost!")
    print()
    playagain = input("Do you want to Play Again? (y/n in lower case): ")
    print("------------------------------------------------------------------------")
    if playagain != "y":
        break