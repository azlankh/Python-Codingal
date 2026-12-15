import random
print("I have chosen a Random Number. Try guessing it between 1 and 50!!")
attempt = 5
num = random.randint(1, 50)
print("You are having ❤️ ❤️ ❤️ ❤️ ❤️ left.")
while attempt > 0:
    ans = int(input("Enter a number:"))
    attempt = attempt - 1
    if ans == num:
        print()
        print("Yay! Your number was", num)
        print("You still have", attempt,"attempts left.")
        print("Play the project again to get a different number.")
        break
    elif ans < num:
        print()
        print("Your answer is cold.")
    else:
        print()
        print("Your answer is hot.")
    if attempt == 0:
        print("Your answer was", num)
        print("Better luck Next Time!")
        continue
    print("You are having")
        
    for i in range(1, attempt+1):
        print("❤️", end=" ")
    print()
