a=int(input("enter first number:"))
b=int(input("enter second number:"))
c=int(input("enter third number:"))
d=int(input("enter fourth number:"))
e=int(input("enter fifth number:"))
if a>b and a>c and a>d and a>e:
    print("a is greater")
elif b>c and b>d and b>e:
    print("b is greater")
elif c>d and c>e:
    print("c is greater")
elif d>e:
    print("d is greater")
else:
    print("e is greater")