#function- Block of code that performs  specific tasks

def greetings():
    print("Hello goodmorning")

#calling the function
greetings()
greetings()

#function with parameters
def hello(first_name, age):
    print(f"Hello my name is {first_name} and I am {age} years old")
hello("Trevor", 18)
hello("Taitha", 58)

#default parameter value
def deepseek(full_name, course="MIT"):
    print(f"I am {full_name} and I'm learning {course}")
deepseek("Wilson Onyeko")
deepseek("Reuben Alshabab", "Data analytics")

#calculating area of rectangle
def areaofaR(L,W):
    print(f"The area of a rectangle with length {L} and width {W} is {L*W}")
areaofaR(67, 69)
areaofaR(8, 6)

#calculating area of a circle
def aoc(R):
    print(f"The area of a circle of radius {R} is {3.14*R*R}")
aoc(6)
aoc(7)
#Function with return statement- returns a value
def addtWoN(num1, num2):
    sum=num1+num2
    return sum
result=addtWoN(6, 7)
print(result)
print(addtWoN(12, 60))

#function that multiplies
def threen(a, b, c):
    return a*b*c
print(threen(10, 20, 50))

#function that determines even or odd number even number (%2=0)
#function that determine largest of three numbers
#function that takes name and hobby as parameters
#function that divides two numbers
#function that prints the grade depending on marks 80 and above=A 70-79=B 60-69=C 50-59=D below 50=Fail(use input to get the marks from the user)