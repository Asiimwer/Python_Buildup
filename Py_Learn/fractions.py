while True:
        try:
                fraction = input("Fraction: ")
                x,y = fraction.strip().split("/")
                x = int(x)
                y = int(y)
                if (x >= 0 and y >0) and (y >= x) :
                    percentage = round((x/y)*100)
                    if percentage >= 99:
                          print("F")
                    elif percentage <= 1:
                          print("E")
                    else:
                     print(f"{percentage}%")
                    break
                else:
                    fraction = input("Fraction: ")

        except (ValueError,ZeroDivisionError):
            pass

