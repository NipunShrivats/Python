class Student:
    schoolName = "ABC School"

    # @staticmethod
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
