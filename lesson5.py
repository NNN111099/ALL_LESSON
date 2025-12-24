# try:
#     x = int(input("chislo:"))
#     print("vu vvely chislo:", x)
# except:
#     print("error:vvedy chislo").         #proveraaet chtob oshibok ne bulo



# try:
#     x = int("abs")
# except ValueError:
#     print("oshibkaa:nevozmojno preobraazit stroku v chislo")



# try:
#     p = int(input("pervoe:"))
#     o = int(input("vtoroe:"))
#     print("delim:", p/o)
# except ZeroDivisionError:
#     print("nelzaa delit na 0")
# except ValueError:
#     print("error nujno vesty chislo")         #mojno delit ili nelza proverka na error



#FINALY OTVET 

# try:
#     l = int (input("chislo:"))
# except ValueError:
#     print("error")
# else:
#     print("vu vely chislo:" , l)             #bloki: try except
# finally:
#     print("the end")

import time

print("Привет! Я - калкулятор- бот.")
print("Доступные операции: + / - / * / %, history, exit")
while True:
    command = input("/n Введите команду: ")
    if  command == "exit":
         print("Выход из программы.")
         break

    elif command == "history":
         pass

    elif command in ["+", "-", "*", "/", "%"]:
     try:
         a = float(input("Введите первое число: "))
         b = float(input("Введите второе число: "))
         if command == "+":
            result = a + b
         elif command == "-":
            result = a - b
         elif command == "*":
            result = a * b
         elif command == "/":
            result = a / b  
         elif command == "%":
            result = a % b      
         
         print("Результат", result)

     except ZeroDivisionError:
            print("Ошибка: деление на ноль невозможно.")
     except ValueError:
             print("Ошибка: введите корректные числа.")

else:
     print("Неизвестная команда. Пожалуйста, попробуйте еще раз.") 




