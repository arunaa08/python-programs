amount=20000
pin=int(input("Enter PIN :"))
if pin==1974:
    withdrawl=int(input("Enter withdrawal amount :"))
    if withdrawl<=amount:
        amount=amount-withdrawl
        print("Withdrawal Successful")
        print("remaining Balance:",amount)
    else:
        print("Insufficient Balance")
else:
    print("invalid PIN")
