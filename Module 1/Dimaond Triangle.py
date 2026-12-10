rowSize = int(input("Enter the number of Rows: "))
if rowSize%2==0:
    halfDiRow = int(rowSize/2)
else:
    halfDiRow = int(rowSize/2)+1
space = halfDiRow-1
for i in range(1, halfDiRow+1):
    for j in range(1,space+1):
        print(end=" ")
    space = space - 1
    num = 1
    for j in range(2*i-1):
        print(end=str(num))
        num = num+1
    print()
space = 1
for i in range(1,halfDiRow):
    for j in range(1, space+1):
        print(end=" ")
    space = space+1
    num = 1
    for j in range(1, 2*(halfDiRow-i)):
        print(end=str(num))
        num = num+1
    print()