# Classes & Objects

# class
class Vehicle:
    color = "Green"
    type = "Petrol"
    milage = "15"
    model = "Supreme"

# object
v1 = Vehicle()
v2 = Vehicle()
print(v1.color)
print(v1.type)

v1.boot = "265L"
print(v1.boot)

v2.boot = "289L"
print(v2.boot)

# ----------------------------

# instance Attribute - unique for each object
# static methods - now use self method without writing self

class Student:
    schoolName = "ABC School"

    @staticmethod # static
    def __init__( name):
        print("Whenever a new object is Created i am called imidietly")
        name = name
        print("Name-->",name)

    def start(self): # method - functions inside class
        print("When you press cluch this statement runs")

Stu1 = Student("Badass")
Stu2 = Student("Goodass")
Stu1.start()
print(Stu1.schoolName)

# ---------------------------------
# Abstraction & Encapsulation
# Abstraction:- showing only essential features to the users.
# Encapsulation:- Wrapping data + method inside a single unit, data is protected using private variables.
# inheritance:- when one child gets the properties and methods of another class it avoids repeating code.
# polymorphism:- 
    # a. same function name, but diferent behaviour in different classes.
    # b. one function name -> many different behaviours depending on the object calling it.