# from abc import ABC, abstractmethod
# class Animal(ABC):
#     def init(self, name: str, age: float = 0):
#         self.name = name
#         self.age = float(age)

# @abstractmethod
# def sound(self):
#     pass


# class Parrot(Animal):
#     def init(self, name: str, age: float = 0,):
#         self.name = name
#         self.age = float(age)
#     print(f"{self.name}, {self.sge}")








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



class Parrot(Animal):
    def age(self):
        print(f"Her 5-years old")
    def name(self):
        print(f" Her name is Jorik")
    def sound(self):
        print(f"  KRYA-KRYA")
    def eat(self):
        print(f"   Seeds")
    def fly(self):
        print(f"    True")

A = Parrot()
A.age()
A.name()
A.sound()
A.eat()
A.fly()




class Lion(Animal):
    def age(self):
        print(f"Her 7-years old")
    def name(self):
        print(f" Her name is KING")
    def sound(self):
        print(f"  RAAAWR")
    def eat(self):
        print(f"   Meat")
    def hunt(self):
        print(f"    Zebra")

A = Lion()
A.age()
A.name()
A.sound()
A.eat()
A.hunt()






class Elephant(Animal):
    def age(self):
        print(f"Her 14-years old")
    def name(self):
        print(f" Her name is Emirlan")
    def sound(self):
        print(f"  prrrrooo")
    def eat(self):
        print(f"   Grass")
    def spray_water(self):
        print(f"    on people")

A = Elephant()
A.age()
A.name()
A.sound()
A.eat()
A.spray_water()



    