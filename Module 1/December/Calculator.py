def add(P, Q):
    return P + Q
def subtract(P, Q):
    return P - Q
def multiply(P, Q):
    return P * Q
def divide(P, Q):
    return P/Q

print("What Operation do you want to Execute?")
print("a) ADD")
print("b) SUBTRACT")
print("c) MULTIPLY")
print("d) DIVIDE")

choice = input("Please Enter Choice: ")

if choice not in ["a", "b", "c", "d"]:
    print("Write a Proper Input")
else:
    num1 = int(input("Enter 1st Number: "))
    num2 = int(input("Enter 2nd Number: "))

    if choice == "a" or choice == "a)":
        print(num1,"+",num2,"=", add(num1, num2))

    if choice == "b" or choice == "b)":
        print(num1,"-",num2,"=", subtract(num1, num2))

    if choice == "c" or choice == "c)":
        print(num1,"x",num2,"=", multiply(num1, num2))

    if choice == "d" or choice == "d)":
        if num2 == 0:
            print("Can't Divide By 0.")
        else:
            print(num1,"/",num2,"=", divide(num1, num2))

