name = input("Enter your name = ")
acc_num = (input("Enter your account number = "))
balance = float(input("Enter initial deposite amount = "))
print("Acount created successfully")
print("Name = ", name)
print("Account number = ", acc_num)
print("Balance = ", balance)
print("Set a password for your account:")
password = int(input("Enter any four digit number: "))
print("Password created successfully")

while True:
  choice = int(input("Enter your choice:\n1. Deposite Money\n2. Withdraw Money\n3. Check balance\n4. Exit System\n"))
  if choice == 1:
      depo = int(input("Enter how much amount you want to deposite = "))
      num = int(input("Enter your password: "))
      if num == password:
         balance += depo
      else: 
        print("Incorrect password")
  elif choice == 2:
    debt = int(input("Enter how much amount you want to  withdraw = "))
    num = int(input("Enter your password: "))
    if num == password:
          if debt > balance:
             print("Insufficient balance")
          else:
             balance -= debt
    else:
      print("Incorrect password")
  elif choice == 3:
    num = int(input("Enter your password: "))
    if num == password:
       print("Your balance is = ", balance)
    else:
      print("Incorrect password")
  elif choice == 4:
    print("Thank you for using our system")
    break;
  else:
    print("Invalid choice")