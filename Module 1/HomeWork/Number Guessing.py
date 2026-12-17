secret = 27
m_attempts = 5
count = 0
guess = 0

print("🎮 NUMBER GUESSING GAME")
print("I have a secret number between 1 and 50.")
print("You have 5 attempts to guess it.")
print()

while count < m_attempts:
    guess = int(input("Your guess: "))
    count = count + 1

    if guess == secret:
        print()
        print("Correct! You guessed it in", count, "attempt(s)!")
    else:
        
        if guess > secret:
            difference = guess - secret
        else:
            difference = secret - guess

        if difference >= 20:
            print("Very Cold! You are very far away.")
        elif difference >= 10:
            print("Cold. Still quite a distance to go.")
        elif difference >= 5:
            print("Warm! Getting closer...")
        else:
            print("Hot! Almost there!")

        left = m_attempts - count
        if left > 0:
            print("Lives left: ", end="")
            for i in range(left):
                print("❤️ ", end="")
            print()
    print("Game over! You have no more attempts.")
    print("The secret number was:", secret)
