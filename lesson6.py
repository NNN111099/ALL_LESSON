# # print("hi")
# # input()

# def greet():
#     print("hi my name is nnn")
#     print("how your name ?").              svoaa komanda 
# greet()



# def hello(name):
#     print("hi", name)

# hello("john")
# hello("anya")


# def square(x):
#     return x * x
# print(square(6))
    

# def great(name="gost"):
#     print("hi", name)
# great()


# def add(a , b):
#     return a + b
# print(add(3,2))


# x = 10
# def func():
#     x = 7
#     print(x)
# func()
# print(x)



print("Привет! Я - калькулятор-бот.")
print("Доступные операции: +, -, *, /, %, exit")

while True:
    command = input("Введите команду: ")
    if command == "exit":
        print("Выход из программы.")
        break
    if command not in ["+", "-", "*", "/", "%"]:
        print("Неизвестная команда.")
        continue
    try:
        a = float(input("Первое число: "))
        b = float(input("Второе число: "))
        if command == "+":
            print("Результат:", a + b)
        elif command == "-":
            print("Результат:", a - b)
        elif command == "*":
            print("Результат:", a * b)
        elif command == "/":
            print("Результат:", a / b)
        elif command == "%":
            print("Результат:", a % b)
    except ZeroDivisionError:
        print("Ошибка: деление на ноль.")
    except ValueError:
        print("Ошибка: введите числа.")
