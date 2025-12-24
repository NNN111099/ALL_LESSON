# Основные принципы ООП:объектно-ориентированное программирование

# Абстракция – выделение главных характеристик объекта и скрытие несущественных деталей.
# Пример: класс «Автомобиль» – у него есть скорость, цвет, марка, но не указывается, какого цвета болты внутри двигателя.

# Инкапсуляция – объединение данных и методов работы с ними в одном объекте, а также ограничение доступа к внутренним деталям.
# Пример: у автомобиля есть «газ» и «тормоз», но водитель не видит, как именно работает двигатель.


# # from abc import ABC, abstractmethod
# class Bacycle(ABC):
#     def init(self, name):
#         self.name=name

# @abstractmethod
# def sound(self):
#     pass


# class Bike(Bacycle):
#     def sound(self):
#         print(f"Bacycle edet po tratuaru")

# class Car(Bacycle):
#     def sound(self):
#         print(f"Car edet po doroge")

# class Truck(Bacycle):
#     def sound(self):
#         print(f"Truck perevozit tovary")



# ABC= [Car(), Bike(),Truck()]
# for drive in ABC:
#     drive.sound()






class Animal:
    def speak(self):
        print("Животное издает звук")

    def jump(self):
        print("Животное умеет прыгать")



class Dog(Animal):
    def speak(self):
        super().speak()
        print("Собака лает громко!")

d = Dog()
d.speak()

        


class Cat(Animal):
     
    def speak(self):
        print(" мяу мяу!")

    def jump(self):
        print("Передний сальто")


d = Dog()
c = Cat()

d.speak()
d.jump()

c.speak()
c.jump()

animals = [Dog(), Cat()]

for animal in animals:
    animal.speak()