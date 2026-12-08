num = int(input("Enter the number: "))
t = num
numlen = 0

while t>0:
    numlen = numlen+1
    t = int(t/10)
if numlen>=4:
    numlen = int(numlen/2)
    chk = 0
    while num>0:
        rem = num%10
        if chk==numlen:
            midOne = rem
        elif chk==(numlen-1):
            midTwo = rem
        num = int(num/10)
        chk = chk+1
        prod = midOne*midTwo
        print("\n Product of Mid Digits (" +str(midone)+ "*" +str(midtwo)+ ") = ", prod)
else:
    print("\nIts not 4! And it is not more than 4-digit Number")
