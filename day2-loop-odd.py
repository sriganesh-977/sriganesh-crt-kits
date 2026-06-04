num=int(input("enter the number"))
for i in range(1,num+1):
    if(i%2!=0):
        print(i)
#step size
print("-"*35)
for i in range(1,num+1,2):
    print(i)
