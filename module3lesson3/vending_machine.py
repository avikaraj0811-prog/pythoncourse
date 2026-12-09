def calculate_change(paid, price):
    change = paid - price
    return change
snack_price = 25
print("Welcome to the snack vending machine!")
print("Accepted coins are 1, 5, 10, 25")
total_inserted = 0
coins_inserted = 0
while True:
    coin = int(input("Enter only one, five, ten or twenty-five : "))
    if coin!= 1 and coin!= 5 and coin!= 10 and coin!= 25:
        print("Invaild coin, try again")
        continue
    total_inserted += coin
    coins_inserted += 1
    if total_inserted >= snack_price:
        print("Enough money inserted")
        break
change_due = calculate_change(total_inserted, 25)
if change_due == 0:
    pass


else:
    print(f"This is the change due : {change_due}")
print("Thank you for your purchase!")