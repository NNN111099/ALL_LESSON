# def power(x , p=2):
#     return x ** p

# power(power(5))
# print(power(2,3))



# def f(a, / , b , *c):
#     return a + b + c

# print(f(1, 2, 3))



# def area_circle(r):
#     return pi * r ** 2
# print(area_circle(10))



# def min_max(items):
#     return min(items), max(items)
# mn,mx = min_max([3,2,5,3,6])
# print(mn,mx)


# *args , **kwargs


# def total(*args):
#     s = 0
#     for i in args:
#         s += i
#     return s
# print(total(1,2,3))


# def describe_user(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")

# describe_user(name = "erik" ,age = 28, city ="new york")



# def demo(a , b =0 , *args, verbose = False, **kwargs):
#     if verbose:
#         print("a =", a)
#         print("b =", b)
#         print("args =", args)
#         print("kwargs =", kwargs)
#     return a + b + sum(args) + sum(kwargs.values())
# result = demo(1,2,3,4,x = 5, y =6, verbose=True)


# value = [1,2,3]
# print(*value)

# opts = {"sep":"-","end": "\n\n"}
# print("A","B","C", **opts)


# squares = lambda x:x*x
# add = lambda a,b: a+b
# print(squares(5))
# print(add(2,3))


# nums = [4,5,3,2,7]
# print(sorted(nums , key = lambda x: -x))



# words = ["errg", "rgrrg","rwewre"]
# print(sorted(nums , key = lambda x: len(x)))


# nums = [1,2,3,4,5]
# # squared = print(list(map(lambda x: x * x, nums)))


# even = list(filter(lambda x : x % 2  != 0, nums))
# print(even)





# def add_items(item, bag= []):
#     bag.append(item)
#     return bag
# add_items(1)
# add_items(2)

# print(add_items(1),add_items(2))




# def add_items_fixed(item, bag=None):
#      if bag is None:
#           bag = []
#           bag.append(item)
#      return bag
# print(add_items_fixed(1))
# print(add_items_fixed(2))
# print(add_items_fixed(6))



import random
print(f"Random number: {random.randint(1, 10)}")  #random chisla ot 1 do besonecnosty
















