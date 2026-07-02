unit=int(input("enter units:"))
if unit<=100:
    bill=unit*2
    print("bill:",bill)
elif unit<=200:
    bill=(100*2)+((unit-100)*5)
    print("bill:",bill)
elif unit<=300:
    bill=(100*2)+(100*5)+((unit-200)*10)
    print("bill:",bill)