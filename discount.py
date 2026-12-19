valid=False

while valid==False:
    try:
        bill=float(input("Enter the total bill:"))
        discount=float(input("Enter the discount percentage in number:"))
        people=int(input("Enter the number of people:"))

        discount_amount=bill*discount/100
        new_bill=bill-discount_amount
        each_pays=new_bill/people

    except ValueError:
        print("There seems to be an error. Please type numbers only.")

    except ZeroDivisionError:
        print("The number cannot be zero. Please try again.")

    else:
        print("Final Bill:",new_bill)
        print("Each person pays:",each_pays)

        valid=True

    finally:
        print("Attempt finished.")