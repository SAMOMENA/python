#list- Used to store multiple items in a single variable
#lists are ordered, changable and allow duplicates
students=["John", "Mary", "Andrew", "Mark", "Peter"]
print(students)
print(type(students))
#Assessing list item
print(students[0])
print(students[2])
print(students[-1])
print(students[-5])
#changing list item
students[0]="Fred"
students[2]="Timothy"
print(students)
#list methods() sort(), append(), insert(), remove()
#append- Adds an item to the end
students.append("Kate")
print(students)
#insert- Adds an item at a given index
students.insert(3,"Lucy")
print(students)
#remove- removes an item from a list
students.remove("Peter")
print(students)
#sort- sorts alphabetically
students.sort()
print(students)
#len- Returns the length
print(len(students))
#loop
for x in students:
    print(x)
#A list for integers
mynums=[65,66,67,68,69,70]
print(mynums)
for y in mynums:
    print(y)
    