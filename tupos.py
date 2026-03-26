#It is collection of items
#they areodered but cannot be changed(immutable) but allows duplicates
my_courses=("HTML", "CSS", "Bootsrap", "Python")
print(my_courses)
print(type(my_courses))
#Accessing the elements/items
print(my_courses[0])
print(my_courses[3])
print(my_courses[2])
print(len(my_courses))
#loop
for course in my_courses:
    print(course)