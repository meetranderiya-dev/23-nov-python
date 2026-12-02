print("my calculator")
user1 = int(input("enter your number: "))
operator = input("enter your operator: ")
user2 = int(input("enter your second number: "))
if operator == "+":
    result = (user1) + (user2)
    print("Result:", result)
elif operator == "-":
    result =  (user1) -(user2)
    print("Result:", result)
elif operator == "*":
    result = (user1) *(user2)
    print("Result:", result)
elif operator == "/":
    result = (user1) /(user2)
    print("Result:", result)
else:
    print("Invalid operator")