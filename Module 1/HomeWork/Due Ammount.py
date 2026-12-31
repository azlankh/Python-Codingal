def amount(bill, paid):
    return paid - bill
bill = 2.50
paid = 4.00
change = amount(bill, paid)
print("The shopkeeper should return:", change)
