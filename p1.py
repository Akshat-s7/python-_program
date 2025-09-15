# Q1
# for i in range(4):
#     for j in range(5):
#         print("*",end="")
#     print()

#Q2
# n=int(input("enter the no. of stars"))
# for i in range(n+1):
#     for j in range(i):
#         print("*",end="")
#     print()

# Q3
# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end="")
#     print()

# Q4
# for i in range(7):
#     for j in range(1,i):
#         if(j%2==0):
#             print("*",end="")
#         else:
#             print(j,end="")
#     print()

# Q5
# for i in range(5):
#     for j in range(5):
#         if(j==1 or j==2 or j==3):
#             print(" ",end="")
#         else:
#             print("*",end="")

#     print()

# Q6
# for i in range(5):
#     for j in range(5):
#         if (j==0 or j==5-i-1):
#             print("*",end="")
#         else:
#             print(" ",end="")
#     print()

# Q7
# n=int(input("Enter the number"))
# for i in range(n+1):
#     for j in range(n+1-i):
#         print(" ", end="")
#     for k in range(i):
#         print("*", end=" ")
    
#     print()
    
    
# Q8
for i in range(6,0,-1):
    for j in range(6 -1-i):
        print(" ", end="")
    for k in range(i):
        print("*", end=" ")
    
    print()

# # Q9
# for i in range(5):
#     for j in range(5-i):
#         print("*",end="")
#     for k in range(2*i):
#         print(" ",end="")
#     for l in range(5-i):
#         print("*",end="")
#     print()

# # Q10
# for i in range(6,0,-1):
#     for j in range(6-i):
#         print("*",end="")
#     for k in range(2*i):
#         print(" ",end="")
#     for l in range(6-i):
#         print("*",end="")
#     print()


# Q11
# for i in range(5):
#     for j in range(5-i):
#         print("*",end="")
#     for k in range(2*i):
#         print(" ",end="")
#     for l in range(5-i):
#         print("*",end="")
#     print()
# for i in range(5,0,-1):
#     for j in range(5-i):
#         print("*",end="")
#     for k in range(2*i):
#         print(" ",end="")
#     for l in range(5-i):
#         print("*",end="")
#     print()

# # Q12
# for i in range(6):
#     for j in range(1,i):
#         print(j,end="")
#     print()

# Q13
# for i in range(5,1,-1):
#     for j in range(1,i):
#         print(j,end="")
#     print()

# # Q14
# num=1
# for i in range (5):
#     for j in range (i):
#         print(num,end="")
#         num+=1
#     print()

# # Q15
# n=int(input("Enter the number of stars"))
# for i in range(n+1):
#     for j in range(i):
#         print("*",end="")
#     print()
# for i in range(n+1,0,-1):
#     for j in range(i):
#         print("*",end="")
#     print()

        
    
# Question
# num = int(input())
# num1 = int(input())
# count = 0
# while num>0:
#     last = num%10
#     if last==num1:
#         count+=1
#     num//=10
# print(count)




