row = int(input("Enter the number of times the outer loop will print: "))
col = int(input("Enter the number of times the inner loop will print: "))
for i in range(0, row):
    for j in range(0, col):
        print("*",end=" ")
    print()