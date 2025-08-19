a=int(input("ENter the three numbers"))
print(a)
b=int(input("ENter the three numbers"))
c=int(input("ENter the three numbers"))
if(a>b and b>c):
    print(a)
elif(b>a and b>c):
    print(b)
else:
    print(c,"is greater")
