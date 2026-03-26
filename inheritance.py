#inheritance- concept in object-oriented programing(OOP) that allows a class(child/subclass) to inherit attributes and methods from another class(parent/superclass)
#Promotes code reusability
#superclass
class Person:
    def __init__(self, first_name, last_name, age):
        self.first_name=first_name
        self.last_name=last_name
        self.age=age
    def __str__(self):
        return f"The person's name is {self.first_name} {self.last_name} and he is {self.age} years old"
    #function that returns full name of the person
    def get_fullname(self):
        return f"{self.first_name} {self.last_name}"
    def welcome(self):
        return f"Welcome {self.first_name} to the world"
#create an object of the person class
person1=Person("Tralala", "Bombardillo", 17)
print(person1)
print(person1.get_fullname())
print(person1.welcome())
#subclass
class Student(Person):
    def __str__(self):
        return f"The person's name is {self.first_name} {self.last_name} and he is {self.age} years old"
    def welcome(self):
        return f"Welcome {self.first_name} to Emobilis"
#Create an object of the student class
student1=Student("Newton", "Hillary", 16)
print(student1)
#calling the get get_fullname method from the Person class
print(student1.get_fullname())
print(person1.welcome())
#method overiding
print(student1.welcome())