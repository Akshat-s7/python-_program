a=int(input("ENter the 1st side"))
b=int(input("ENter the 2nd side"))
c=int(input("ENter the 3rd side"))
if(a<90 and b<90 and c<90):
    print("its an acute angle")
elif(a>90 and b>90 and c>90):
    print("its and obtuse angle")
elif(a==90 or b==90 and  c==90):
    print("right angle")