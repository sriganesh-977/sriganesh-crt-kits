#addres is same because the data type is same
num1=10
print(num1)
print(id(num1))
num2=10
print(num2)
print(id(num2))
print(num1 is num2)
#addres is not same because the data type is not same
num1=10#integer
print(num1)
print(id(num1))
num2='10'#string
print(num2)
print(id(num2))
print(num1 is not num2)