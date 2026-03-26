#stores key value pairs in a single variable
student={
    "name":"Trevor",
    "age":18,
    "course":"MIT",
    "country":"Kenya",
}
print(student)
print(type(student))
#Assesing a value
print(student["name"])
print(student["country"])
print(student["age"])
print(student["course"])
#updating a value
student["course"]="Python"
print(student)
#Adding a new key pair value
student["city"]="Siaya"
print(student)
#Print all the keys
print(student.keys())
#print all the values
print(student.values())
#printing all key valuepairsin the dictionary
print(student.items())
#Looping through dictionary keys
for x in student.keys():
    print(x)
#Looping through dictionary values
for y in student.values():
    print(y)
#Looping through a dictionary key value pairs
for a,b in student.items():
    print(f"{a}: {b}")