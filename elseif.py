#used to add another condition to test
"""
if condition:
    block of code to be executed if condition is true
elif condition2:
    block of code to be executed if condition 2 is true
else:
   block of code to be executed if neither of the conditions are true
"""
a=5
if a>10:
    print(f"{a} is greater than 10")
elif a<5:
    print(f"{a} is less than 5")
elif a==5:
    print(f"{a} is equal to 5")
else:
    print(f"{a} is not less than or greater than 10")

"""
a program that asks user to enter marks and print the grade
80-100=A
60-79=B
40-59=C
20-39=D
<=fail
0-29=E
"""   

marks=int(input("Enter your marks to display your grade:"))
if marks>=80 and marks<=100:
    print("A")
if marks>=60 and marks<=79:
    print("B")
if marks>=40 and marks<=59:
    print("C")
if marks>=20 and marks<=39:
    print("D")
if marks>=0 and marks<=19:
    print("E") 

    # alternative

if marks>=80 and marks<=100:
    print(f"{marks} is grade A")
elif marks>=60 and marks<=79:
    print(f"{marks} is grade B")
elif marks>=40 and marks<=59:
    print(f"{marks} is grade C")
elif marks>=20 and marks<=39:
    print(f"{marks} is grade D")
else:
    print("fail")

"""
a program that asks for user age and prints
18-25=young adult
26-40=adult
41-65=mature adult
65>=elderly
<18=children
"""