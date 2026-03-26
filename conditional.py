"""if condition:
       block of code to be executed if condition is true
"""
x=5
if x>3:
    print(f"{x} is greater than {3}")
print("outside of the if statement")
"""
if..else
if condition:
       block of code to be executed if condition is true
else:
    block of code to be executed if the condition is false
"""
age=18
if age>=21:
    print("you can drink alcohol")
else:
    print("You are not eligible to drink alcohol")
#a program that asks users for age to determine if he can vote
user_age=int(input("enter your age"))
if user_age>=18:
    print("you are legible to vote")
else:
    print("you cannot vote")
#a program that asks user for a number and checks if it is even or odd
#even number %2==0
#a 
num=int(input("enter a number to check if even or odd"))
if num %2==0:
    print(f"{num} is an even number")
else:
    print(f"{num} is an odd number")
