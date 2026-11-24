units = int(input("Enter the Number of Elctricity Units Consumed: "))
if(units < 50):
    amount = units * 2.60
    surchange = 25
elif (units <= 100):
    amount = 130 + ((units - 50) * 3.25)
    surchange = 35
elif (units <= 200):
    amount = 130 + 162.50 + ((units - 100) * 5.26)
    surchange = 45
else:
    amount = 130 + 162.50 + 526 ((units - 200) * 8.45)
    surchange = 75

total = amount + surchange
print()
print("Electricity Bill = %.2f" %total)