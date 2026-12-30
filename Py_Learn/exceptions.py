# This is a lesson on Exceptions

#Using Try and Except to capture some errors
def main():
    x = get_int()
    print(f"x is {x}")

def get_int():
    while True:
        try:
            x = int(input("What's x?  "))
            return x
        except ValueError:
            print(f"x is not an integer")
    
main()
#Even if we are catching the error, since we dont know what error it could be, the above code only facilitates only for the ValueError
