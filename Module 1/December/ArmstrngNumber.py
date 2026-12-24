num = int(input("ENTER A NUMBER: "))
sum = 0

temp = num
while temp > 0:
    digit = temp%10 #gives last digit...
    sum += digit ** 3
    temp //= 10 #gives rest of the digits...

if num == sum:
    print(num, "is a Armstrong number..")
else:
    print(num, "is not a Armstrong Number")