#shopping discount checker
# Q)a super market offers a 10% discount if the total bill amount is greater than 500
num=int(input("enter the total amount"))
if(num>=500):
    print("discount is applicable")
elif(num<500):
    print("discount is not applicable")