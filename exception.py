valid=False
while not valid:
    try:
        n=int(input("Enter a number:"))
        valid=True

    except ValueError:
        print("Invalid")




try:
    number=int(input("Enter a number:"))
    print("The number entered is ",number)
except ValueError as ex:
    print("Exception ",ex)