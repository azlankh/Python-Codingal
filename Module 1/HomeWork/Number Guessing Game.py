
secret = 27
attempts = 5
count = 0
guess = 0

print("NUMBER GUESSING GAME")
print("I have chosen a number between 1 and 50.")
print("You have 5 attempts to guess what is it.")
print("After each wrong guess, I will tell you if you are close to the number or not.")
print()

while count < max_attempts and guess != secret:
    guess = int(input("Your guess: "))
    count = count + 1

    if guess == secret:
        print()
        print("Nice! You guessed it in", count, "attempt(s)!")
        print("Well done!!")
    else:
        if guess > secret:
            diff = guess - secret
        else:
            diff = secret - guess

        if diff >= 20:
            print("You are so far away.")
        elif diff >= 10:
            print("Still quite a far away.")
        elif diff >= 5:
            print("You are Getting closer...")
        else:
            print("Almost there!")

        remaining = max_attempts - count
        if remaining > 0:
            print("Lives left: ", end="")
            for i in range(remaining):
                print("❤️ ", end="")
            print()
            print()
if guess != secret:
    print("Game over! You have no Attempts Remainning.")
    print("The secret number I chose was:", secret)
