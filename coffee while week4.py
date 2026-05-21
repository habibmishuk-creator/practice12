while True:
  print("\nwelcome to the cofee shop:")
  print("manu:")
  print("enter 1. for cappuccino") 
  print("enter 2. for expresso")
  print("enter 3.for latte")
  choice =int(input("enter the number:"))
  if choice == 1:
   print("have your cappucciino.")
  elif choice == 2:
   print("have your expresso.") 
  elif choice == 3:
   print("have your latte.")   
   break
  else:
    print("invalid number.")
  age =int (input("enter your age:"))
  if age <15:
    print("sorry, you are not aligible.")   
    
  else:
     print("have your cofee")