a=int(input("enter a value:"))
b=int(input("enter b value:"))
c=int(input("enter c value"))
if a>=b and a>=c:
    print("Largest=",a)
elif b>=a and b>=c:
    print("largest=",b)
else:
    print("largest=",c)   