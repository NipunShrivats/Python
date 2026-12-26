# name = "Nipun"
# print((name + "\n") * 10)

# print(id(name)) 

# n = 90
# print(n)

# # name = input("Enter your name: ")
# # print("Your Name: ", name)

# # Data types

# # diameter = int(input("Input the value of diameter: "))
# # radius = diameter/2
# # area = 3.14*(radius**2)
# # print("area: ", area)

# # print(type(radius))

# sarbh = "Welcome bitch"
# print(sarbh[3:8])

# # --------------
# marks = 90

# if (marks>=90):
#     print("Your grade is A")


# # LISTS

# food = ["Chole Bhatore", "Waffle", "Gulab Jamun", "Apple"]
# print(len(food))
# print(food[1]) 

# # Tuples - immutable

# food = ("Chole Bhatore", "Waffle", "Gulab Jamun", "Apple")
# print(len(food))
# print(food[1]) 


# # Dictionary - key value

# dict1 = {
#     "name":"Saumya Singh",
#     "id":"@saumya_singh",
#     "sex":"Female",
#     "age":21,
# }

# print(type(dict1["name"]))
# print(type(dict1["age"]))

# dict1["sapna"] = "Nahi hai"
# print(dict1["sapna"])
# print(dict1.keys())

# # Sets

# # unorderd - indexing will not work

# set1 = {
#     "Python", "Java", "C++", "Python"
# }

# print(set1)

# # -----------------------------

# # LOOPS

# num = 1

# while num<=100:
#     print("Saumya Singh")
#     num+=1


# foodList = ["Cake", "Pastry", "Momo"]

# for item in foodList:
#     print(item)

# collegesList = ("ABC", "PWD", "DONE")

# for i in range(1,10):
#     print("i:", i)


# # range (start, stop, forward/backward) for decresing order
# # range(10, 0, -1), (1, 10)

# def sumFunc():
#     a=4
#     b=8
#     sum=a+b
#     print(sum)

# sumFunc()


# -------------------------------

# File handling

file = open("mast.txt", "r")
data = file.read()
print("->", data.upper())

if "live" in data:
    print("Its present")

file1 = open("report.txt", "a")
# file1.write("\nAll Settings")
# file1.write("learning python!")
file.close() 



with open("report.txt", "r") as f:
    # print(f.readline())
    # print(f.read())
    # print(f.readlines())
    print(len(f.readlines()))


# 
import shutil as sh
import os

# sh.copy("report.txt", "rep1.txt")
# os.rename("rep1.txt", "faltu.txt")
os.remove("faltu.txt")
