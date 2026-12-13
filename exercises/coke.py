amount_due = 50

while amount_due > 0:
    print("Amount due:", amount_due)
    coin = int(input("insert coin: "))

    if coin == 25 or coin ==10 or coin == 5:
        amount_due = amount_due - coin


change_owed = 0 - amount_due
print("Changed owed:", change_owed)
