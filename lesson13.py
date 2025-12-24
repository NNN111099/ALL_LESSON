# import json
# import random
# import time 
# from abc import ABC, abstractmethod
# from typing import List

# def clampy(v, a =0, b=9999):

#     return max(a, min(b,v))


# def read_int(prompt: str, min_val: int = None, max_val: int = None) -> int:
#     """Читает int из ввода с защитой."""
#     while True:
#         try:
#             s = input(prompt)
#             val = int(s)
#             if (min_val is not None and val < min_val) or (max_val is not None and val > max_val):
#                 print(f"Введите число между {min_val} и {max_val}.")
#                 continue
#             return val
#         except ValueError:
#             print("Ошибка: введите целое число.")


# # -------------------------
# #     КЛАССЫ ПРЕДМЕТОВ
# # -------------------------

# class Item:
#     """Базовый предмет."""
#     def init(self, name: str, description: str = "", weight: float = 0.0, value: int = 0):
#         self.name = name
#         self.description = description
#         self.weight = float(weight)
#         self.value = int(value)

#     def use(self, user, target=None):
#         """Что происходит при использовании предмета. Переопределяется."""
#         print(f"{self.name} нельзя использовать прямо так.")

#     def to_dict(self):
#         return {"type": self.class.name, "name": self.name, "description": self.description,
#                 "weight": self.weight, "value": self.value}

#     @classmethod
#     def from_dict(cls, d):
#         t = d.get("type", "Item")
#         if t == "Weapon":
#             return Weapon(d["name"], d.get("attack", 0), description=d.get("description",""), value=d.get("value",0))
#         if t == "Consumable":
#             return Consumable(d["name"], d.get("heal",0), description=d.get("description",""), value=d.get("value",0))
#         # default
#         return Item(d["name"], d.get("description",""), d.get("weight",0.0), d.get("value",0))


# class Weapon(Item):
#     """Оружие, увеличивает урон при атаке."""
#     def init(self, name: str, attack: int, description: str = "", value: int = 0):
#         super().init(name, description, weight=1.0, value=value)
#         self.attack = int(attack)

#     def to_dict(self):
#         d = super().to_dict()
#         d["attack"] = self.attack
#         return d

#     def str(self):
#         return f"Weapon({self.name}, atk={self.attack})"


# class Consumable(Item):
#     """Съедобный предмет, восстанавливает HP."""
#     def init(self, name: str, heal: int, description: str = "", value: int = 0):
#         super().init(name, description, weight=0.2, value=value)
#         self.heal = int(heal)

#     def use(self, user, target=None):
#         # target игнорируется — применяется к пользователю
#         healed = user.heal(self.heal)
#         print(f"{user.name} использовал {self.name} и восстановил {healed} HP.")

#     def to_dict(self):
#         d = super().to_dict()
#         d["heal"] = self.heal
#         return d

#     def str(self):
#         return f"Consumable({self.name}, heal={self.heal})"


# # -------------------------
# #    АБСТРАКТНЫЙ CHARACTER
# # -------------------------

# class Character(ABC):
#     def __init__(self,name: str,max_hp:int=100, attack:int=10, defence: int = 5):
#         self.name = name
#         self.__max_hp = clampy(int(max_hp), 1,9999 )
#         self.hp = int(self.__max_hp)
#         self.attack = int(attack)
#         self.defence = int(defence)


# @property
# def hp(self):
#     return self.__hp


# @hp.setter
# def hp(self, value):
#     self.hp = clampy(int(value), 0, self.max_hp)
    



















































































































# # def read_int(promt:str, min_val: int=None, max_val: int = None) -> int:

# #     while True:
# #         try:
# #             s = input(promt)
# #             val = int(s)
# #             if (min_val is not None and val< min_val) or (max_val is not None and val > max_val):
# #                 print(f"{min_val}   {max_val}")
# #                 continue
# #             return val
# #         except ValueError:
# #             print(f"")



# # #
# # #
# # #


# # class Item:

# #     def __init__(self, name:str, description:str = "", weight: float = 0.0, value: int = 0 ):
# #         self.name = name
# #         self.description = description
# #         self.weight = float(weight)
# #         self.value = int(value)

# #     def use(self, user, target= None):

# #         print(f"{self.name}")


# #         def to_dict(self):
# #             return {"type": self.class.name, "name": self.name, "description", "weight": self.weight, "value"}

# # @classmethod
# # def from_dict(cls, d):
# #     t= d.get("type", "item")
# #     if t =="Weapon":
# #         return Weapon(d["name"], d.get("attack", 0),
# #                       description = d.get("description", ""),
# #                       value = d.get("value", 0))
# #     if t == "Comsumtable":
# #         return Comsumtable(d["name"], d.get("heal", 0)
# #                            description = d.get("description", ""),
# #                            value = d.get("value", 0))
# #     return Item(d["name"], d.get("description", ""), d.get("weight", 0.0),
# #                 d.get("value", 0))


# # class Weapon (Item):

       