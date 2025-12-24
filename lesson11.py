# #   *args  принимает любое колличество аргументов в виде кортежа


# def add_numbers(*args):
#     return sum(args)

# print(add_numbers(1,2,3))
# print(add_numbers(5,10,20,30))


# #  **kwargs  принимает именнованные аргументы в виде словаря
# def print_user(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")

# print_user(name = "Нурдоолот", age = 15, city = "Bishkek")



# square = lambda x: x * x
# print(square(5))


# nums = [5, 2, 9, 1]

# print(sorted(nums, key=lambda x : -x ))


# with open("notes.txt", "w") as file:    #pishet v faail
#     file.write(" my day")

# with open("notes.txt", "r") as f:      #otcruvaet v terminale
#     for line in f:
#         print(line.strip())

# with open("notes.txt", "a") as f:       #add v sushestvuushiy faail 
#     f.write("hjvbhkjbjdfbnjk\n")


# f = open("data.txt", "w")
# f.write("hello, my name is Luice")
# f.close()

# with open("data2.txt", "w") as f:
#     f.write("go away!")



# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         print(f"hello, my name is {self.name}, i am {self.age} years old")

# user = Person("alina", 20)
# user.greet
from abc import ABC, abstractmethod
class Animal(ABC):
    def age(self):
        print("age")
    def name(self):
        print("name")
    def sound(self):
        print("sound animal")
    def eat(self):
        print("food")




class Lion(Animal):
    def age(self):
        print(f"He is 8-years old")
    def name(self):
        print(f" His name is Simba")
    def sound(self):
        print(f" ROAR-RROAR")
    def eat(self):
        print(f"   Meat")
    def run(self):
        print(f"    True")