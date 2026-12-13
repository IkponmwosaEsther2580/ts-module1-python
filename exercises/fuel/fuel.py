
while True:
    try:
        fraction = input("Fraction: ")
        x, y = fraction.split("/")
        x = int(x)
        y = int(y)
        percent = round(x / y * 100)
    except ValueError:
        print("Please enter a fraction like 3/4")
    except ZeroDivisionError:
        print("The bottom number cannot be 0")
    else:
        if percent < 0 or percent > 100:
            print("The top number cannot be bigger than the bottom number")
        elif percent <= 1:
            print("E")
            break
        elif percent >= 99:
            print("F")
            break
        else:
            print(f"{percent}%")
            break
