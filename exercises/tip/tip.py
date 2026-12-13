

meal_cost = float(input("Enter the cost of your meal"))
tip_percentage = float(input("Enter tip percentage"))


tip =  meal_cost * tip_percentage / 100 
print(f"Tip: ${tip:.2f}")
                         
