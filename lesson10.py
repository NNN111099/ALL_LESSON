# from math import pi

# def имя функции(параметр):
#     """Описание функции."""
#     return параметр * 2

# def hello(name):
#     print("привет", name)
    
# hello("мир")

# def power(x, p=2):
#     return x  p

# print(power(5))
# print(power(2, 3))

# def f(a, /, b, *, c):
#     print(a, b, c)
#     return a + b + c

# f(1, 2, c = 3)


# def area_circle(r):
#     return pi * r  2
# print(area_circle(10))

# def min_max(items):
#     return min(items), max(items)


# mn,mx = min_max([3,1,7,10])
# print(mn, mx)


# print()

# *args, произвольное количество позиционных аргументов.     kortej
# **kwargs произвольное количество именованных аргументов.    slovar

# def total (*args):
#     s = 0
#     for i in args:
#         s += i
#     return s

# print(total(1,2,3))



# def describe_user(**kwargs):
#    for key, value in kwargs.items():
#          print(f"{key}: {value}")

# describe_user(name ="Erik", age = 29, city = "New York")


# def demo(a , b=0, *args, verbose = False, **kwargs):
#     if verbose:
#         print("a =", a)
#         print("b =", b)
#         print("args =", args)
#         print("kwargs =", kwargs)
#     return a + b + sum(args) + sum(kwargs.values())

# result = demo(1, 2, 3, 4, x=5, y=6, verbose=True)


# value = [1,2,3]
# print(*value)  # распаковка списка

# opts = {"sep": " - ", "end": "\n\n"}
# print("A","B","C", **opts)  # распаковка словаря


# squares = lambda x : x * x

# add = lambda a,b: a + b

# print(squares(5))

# print(add(2,3))





# nums = [4,5,2,9,1]
# print(sorted(nums, key = lambda x: -x))

words = ["apple", "banana", "cherry", "date"]
print(sorted(words, key = lambda x: len(x)))


# nums = [1,2,3,4,5]
# squared = print(list(map(lambda x: x * x, nums)))


# even = list(filter(lambda x: x % 2  != 0, nums))
# print(even)


# def add_item(item, bag=[]):
#     bag.append(item)
#     return bag

# print(add_item(1))
# print(add_item(2)) # сохраняется состояние списка bag
# print(add_item(3))


# def add_item_fixed(item, bag=None):
#     if bag is None:
#         bag = []
#     bag.append(item)
#     return bag

# print(add_item_fixed(1))
# print(add_item_fixed(2)) # каждый раз создается новый список bag



# def hello():
#     print("Привет, пользователь!")


# hello()
# hello


# def foo():
#     pass

# print(foo())  # None
# print(type(foo()))  # NoneType


# def name():  обьявление функции

# *args         кортеж дополнительных позиционных аргументов

# **kwargs       словарь дополнительных именованных аргументов

# return x                  возвращает значение x

# f(*seq), g(**dict)       распаковка

# lambda x: expr           анонимная функция


# func = [lambda: i*i for i in range(3)]
# print([f() for f in func]) # все функции ссылаются на одну и ту же i

# funcs = [lambda x=i: x*x for i in range(3)]
# print([f() for f in funcs]) # каждая функция запоминает свое значение 





# f = open("dataa.txt", "w")
# f.write("hello")
# f.close()



# with open("dataa.txt", "w") as f:
#     f.write("hello")



