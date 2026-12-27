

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
