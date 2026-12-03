print("=====Perfect Gift finder=====")
name=input("Enter your name:")
reciever=input("The reciever is your(parent/cousin/friend):")
occasion=input("Enter the ocassion(birthday/other):")
if reciever=="parent" and occasion == "birthday":
    print("The best gift option is a birthday card or a hand-baked cake!")
elif reciever=="parent" and occasion == "other":
    print("The best gift option is something handmade with care!")
elif reciever=="cousin" and occasion == "birthday":
    print("The best gift option is a birthday card along with their favourite candy!")
elif reciever=="cousin" and occasion == "other":
    print("The best gift option is their favourite candy or toy!")
elif reciever=="friend" and occasion == "birthday":
    print("The best gift option is a birthday card along with their favourite candy or toy!")
elif reciever=="friend" and occasion == "other":
    print("The best gift option is something simple, such as a snack you can share!")
else:
    print("Invalid answer, please check.")
print("=======THANK YOU=======")
print("we hope they love the gift you chose with care,",name)