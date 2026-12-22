a=int(input("enter a value:"))
b=int(input("enter b value:"))
lcm = max(a,b)
while True:
    if lcm%a==0 and lcm%b==0:
        break
    lcm += 1
print(lcm)