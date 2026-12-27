

def calculator():
    print("Welcome to my calculator")
    
    num1 = int(input("Input number 1 : "))
    operator =  input("Input operator(+,-,/,*): ")
    num2 = int(input("Input number 2 : "))
    if operator == "/":
        while num2 == 0:
            print("Cannot divide by zero")
            num2 = int(input("Input number 2 : "))
        result =  division(num1,num2)
        return result
    elif operator == "-":
        result = subract(num1,num2)
        return result
    elif operator == "+":
        result = add(num1,num2)
        return result
    elif operator == "*":
        result = multiply(num1,num2)
        return result
    else : print("Invalid input")
def add(num1,num2):
    addition = num1+num2
    return addition
def subract(num1,num2):
    subraction = num1 - num2
    return subraction
def multiply(num1,num2):
    multiplication = num1*num2
    return multiplication
def division(num1,num2):
    division = num1/num2
    return division
answer= calculator()
print(float(answer))

# More functions 
def main():
        time_input = input("What time is it : ")
        decimal_time = convert(time_input)
        if decimal_time >= 7.0 and decimal_time <=8.0:
                print("breakfast time")
        elif decimal_time >=12.0 and decimal_time <=13.0:
                print("lunch time")
        elif decimal_time >= 18.0 and decimal_time  <=19.0:
                print("dinner time")
    
def convert(time):
        hrs,mins = time.split(":")
        hours = int(hrs)
        minutes = int(mins)/60
        decimal_time = hours+minutes
        return decimal_time

if __name__ == "__main__":
        main()

# Vending machine :

insert = int(input("Insert Coin : "))
price = 50
print("Amount Owed : 50 ")
if insert  in (5,10,25):
    due = price - insert
    while due > 0:
          print(f"Amount due: {due}")
          insert = int(input("Insert Coin : "))
          due = due - insert
          if due < 0:
               print(f"Change Owed : {due*-1}")
               
          if due == 0:
               print("Amount Due: 0")
else : 
      print("Amount due: 50")
      insert = int(input("Insert coin : "))
