amount=float(input("enter amount:"))
if amount>=3000:
    discount=amount*0.30
    
    print("discount:",discount)
    totalamount=amount-discount
    print( "total amount:",totalamount)
elif amount>=2000:
    discount=amount*0.20
    print("discount:",discount)
    totalamount = amount-discount
    print("total amount:",totalamount)
elif amount>=1000:
    discount=amount*0.10
    print("discount:",discount)
    totalamount = amount - discount
    print("total amount:", totalamount)
else:
    print("discount is zero")
