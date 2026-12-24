oper = input("Enter the operation(add/subtract/multiply/divide):")
try:
    num1 = int(input("Enter the first number:"))
    num2 = int(input("Enter the second number:"))
except ValueError:
    print("Please enter an integer number.")
    

def add(num1,num2):
    try:
        result=num1+num2
        return result
    except ValueError:
        print("Please enter an integer number.")

def subtract(num1,num2):
    try:
        result=num1-num2
        return result
    except ValueError:
        print("Please enter an integer number.")

def multiply(num1,num2):
    try:
        result=num1*num2
        return result
    except ValueError:
        print("Please enter an integer number.")

def divide(num1,num2):
    try:
        result=num1/num2
        return result
    except ValueError:
        print("Please enter an integer number.")
    except ZeroDivisionError:
        print("Cannot divide by zero")


if oper=="add":
        ans=add(num1,num2)
        print("The result is",ans)

elif oper=="subtract":
    ans=subtract(num1,num2)
    print("The result is",ans)

elif oper=="multiply":
    ans=multiply(num1,num2)
    print("The result is",ans)

elif oper=="divide":
    ans=divide(num1,num2)
    print("The result is",ans)