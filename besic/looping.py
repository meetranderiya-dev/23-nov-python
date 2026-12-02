#for,while
# for i in range(1,11):
#   print(i)
#for i in range(5,10,2):
#    print(i)
#for i in range(10,0,-1):
#    print(i)
#from unittest import case


#i =20
#while i > 0:
#    print(i)
#    i-=1


from ast import operator


k=0
while k ==0:
    a = int(input("enter your number: "))
operator  = int(input("enter choice:[+,-,*,/]"))
b = int(input("enter your number: "))
match(operator):
    case 1:
        print(f"addition: {a + b}")
    case 2:
        print(f"subtraction: {a - b}")
    case 3:
        print(f"multiplication: {a * b}")
    case 4:
        print(f"division: {a/b}")
    case _:
        print("Invalid operator")
k= int (input("do you want to continue ? press 1 else press 0 for exit:"))
