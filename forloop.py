#for loop is used to iterate over a squence (list, tuple, string)etc
#syntax for loop
#for variable in sequence:
#code to be executed
#loop through a list
fruits=["apples", "watermelon", "banana", "pineapple"]
for fruit in fruits:
    print(fruit)
#loop through a string
message="hello"
for x in message:
    print(x)
#loop through a range of numbers (start, stop, step)
range(6)
for i in range(6):
    print(i)
for z in range(10,15):
    print(z)
for a in range(2,10,2):
    print(a)
#break statement is used to terminate the loop when a certain condition is met
courses=("Pyhton", "HTML", "CSS", "Bootstrap")
for course in courses:

    if course=="CSS":
        break
    print(course)