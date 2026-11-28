# """ Here we learn about loops"""
# print(__doc__)

# for i in range(1,25): # in range function there is a (start,stop,end)
# # point to control the range of loop
#     print(i,end=" ")

# print("\n")
# for i in range(30,0,-1):
#     print(i,end=" ")
# print("\n")
# # print table of any number with the help of 
# x=int(input("Enter the table you want: "))
# for i in range(0,11):
#     print(x,"*",i,"=",x*i)
# print("\n")
# print("another way to wrte tables")

# n= int(input("Which table you want: "))
# for i in range(n,(n*10)+1,n): #in range n*10+1 means (7,71,7) 
#     # we write n for reusability
#     print(i, end=" ")


#  for loops in strings
a = "Hi Iam laerning loops in python"
# for i in range(len(a)):
#     print(a[i],end=" ") 
#     # here i represents index number but a[i] 
#     # represents characters


# a = "Hi Iam laerning loops in python"
# for i in a:
#     # direct accessing of characers
#     print(i,end=" ")


print("break\ continue \ else statements")
for i in range(45):
    if i==5:# 5 doesnot print 
        break
    else:
        print(i)





    
