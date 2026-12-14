n1=int(input("enter a number n1:"))
n2=int(input("enter a number n2:"))
n3=int(input("enter a number n3:"))
#print(f"addition:{n1+n2}")
#print(f"Subtractiontion:{n1-n2}")
#print(f"Multiplication:{n1*n3}")
# add=n1+n2+n3
# sub=n1-n2-n3
# multi=n1*n2*n3
if n1<0 or n2<0 or n3<0:
    print("enter positive numbers only.")
else:
    ch =input("enter your choice(add,sub,multi):")
    if ch=="add":
        add=n1+n2+n3
        print("addition:",add)
    elif ch=="sub":
        sub=n1-n2-n3
        print("subtraction:",sub)
    elif ch=="multi":
        multi=n1*n2*n3
        print("multiplication:",multi)
    else:
         print("enter a valid operation")