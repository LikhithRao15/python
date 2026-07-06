balance=43500
pin=1234
otp=1597

print("Your payment has been initiaslising ....Please wait")
while True:
    print("select the option")
    print("1.withdraw\n2.check balance\n3.cancel\n4.deposit\n5.reset pin")
    option=int(input())
    if option==1:
        chance=1
        user_pin=int(input("Enter the pin:"))
        while user_pin!=pin:
            chance+=1
            print("Wrong pin please try again..")
            if chance<=3:
                user_pin=int(input("enter the pin"))
            else:
                print("please visit the bank")
                exit()
        else:
            amount=int(input("Enter the amount:"))
            if amount>balance:
                print("Insufficient balance")
            else:
                balance-=amount
                print("Please collect your money")
                print("Thank you....")
        
    elif option==2:
        user_pin=int(input("Enter the pin:"))
        chance=1
        while user_pin!=pin:
            chance+=1
            print("Wrong pin please try again..")
            if chance<=3:
                user_pin=int(input("enter the pin"))
            else:
                print("please visit the bank")
                exit()
        else:
            print("your balance is: ",balance)
    elif option==3:
        print("thank you for visiting....")
        print("Collect you card") 
        exit()
    elif option==4:
        user_pin=int(input("Enter the pin:"))
        chance=1
        while user_pin!=pin:
            chance+=1
            print("Wrong pin please try again..")
            if chance<=3:
                user_pin=int(input("enter the pin"))
            else:
                print("please visit the bank")
                exit()
        else:
            debitamount=int(input("Entre the amount:"))
        if debitamount>30000:
            print("Please visit the bank")
        else:
            balance+=debitamount
            print("Amount debited successfully")
    elif option==5:
        account=input("Enter account number:")
        number=input("Enter the phone number")
        print("Enter the otp:")
        user_otp=int(input())
        if user_otp==otp:
            pin=int(input("Enter the new pin:"))
            print("Green pin changed successfully")
        else:
            print("Invalid otp")
    else:
        print("Invalid option selected")
        exit()
