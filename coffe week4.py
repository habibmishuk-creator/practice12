age = int(input("enter your age:"))
if age <15:
    print("sorry, you are not aligible.")
else:
    print("\nwelcome to the cofee shop:")
    print("manu:")
    print("enter 1. for cappuccino")
    print("enter 2. for expresso")
    print("enter 3.for latte")
    choice =(input("enter the number:"))
    if choice == "1":
        print("have your cappucciino.")
    if choice == "2":
        print("have your expresso.")
    if choice == "3":
        print("have your latte.")   
    else:
        print("invalid number.")
        