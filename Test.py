print("=====Perfect Gift finder=====")
name=input("Enter your name:")
reciever=input("The reciever is your(parent/cousin/friend):")
occasion=input("Enter the ocassion(birthday/other):")
time=("How much time do you have?(days, in number. eg.3):")
if reciever=="parent" and occasion == "birthday":
    print("The best gift option is a birthday card or a hand-baked cake!")
    if time >= 10:
        print("You have plenty of time to choose the gift with care!")
    else :
        print("You have to choose the gift carefully but quickly as you don't have much time!")
elif reciever=="parent" and occasion == "other":
    print("The best gift option is something handmade with care!")
    if time >= 10:
        print("You have plenty of time to choose the gift with care!")
     else :
        print("You have to choose the gift carefully but quickly as you don't have much time!")
elif reciever=="cousin" and occasion == "birthday":
    print("The best gift option is a birthday card along with their favourite candy!")
    if time >= 10:
        print("You have plenty of time to choose the gift with care!")
    else :
       print("You have to choose the gift carefully but quickly as you don't have much time!")
elif reciever=="cousin" and occasion == "other":
    print("The best gift option is their favourite candy or toy!")
    if time >= 10:
        print("You have plenty of time to choose the gift with care!")
    else :
        print("You have to choose the gift carefully but quickly as you don't have much time!")
elif reciever=="friend" and occasion == "birthday":
    print("The best gift option is a birthday card along with their favourite candy or toy!")
    if time >= 10:
        print("You have plenty of time to choose the gift with care!")
    else :
        print("You have to choose the gift carefully but quickly as you don't have much time!")
elif reciever=="friend" and occasion == "other":
    print("The best gift option is something simple, such as a snack you can share!")
    if time >= 10:
        print("You have plenty of time to choose the gift with care!")
    else :
        print("You have to choose the gift carefully but quickly as you don't have much time!")
else:
    print("Invalid answer, please check.")
print("=======THANK YOU=======")
print("we hope they love the gift you chose with care,",name)