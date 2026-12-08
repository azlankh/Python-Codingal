low = int(input("Enter a number for Low: " ))
up = int(input("Enter a number for Up: "))

print("From", low,"to", up,"which are prime numbers are: ")

for num in range(low, up):
    if num > 1:
        for i in range(2, num):
            if (num % i) == 0:
                break
        else:
            print(num)