#a = 10
#b = 20
#c = 30
#if a > b and a > c:
#    print("a is greatest")
#elif b > c:
#    print("b is greatest")
#else:
#    print("c is greatest")

marks = int(input("enter your marks:"))
if marks >=90:
    print("Grade A")
elif marks >=80:
    print("Grade B")
elif marks >=70:
    print("Grade C")
elif marks >=60:
    print("Grade D")
elif marks >=50:
    print("Grade E")
elif marks >=40:
    print("Grade F")
else:
    print("fail")

if marks > 100 or marks < 0:
    print("invalid marks")
