age = 18

if age >16:
   print("vy tolko mojete vodit")
elif age == 18:
   print("vy mojete poluchit praava")
else:
   print("vy eche ne mojete vodit")
chislo = 29

if chislo % 2 ==0:
   print("chislo chetnoe")
else:
   print("chislo ne chetnoe")


hour = int(input("vvedite chas (0-23):"))
if 0 <=hour<=5:
    print("dobroy nochi!")
elif 6<=hour<=11:
    print("dobroye utro!")
elif 12<=hour<=17:
    print("dobryy den!")
elif 18<=hour<=23:
    print("dobryy vecher!")
else:
    print("OSHIBKA: VVEDITE CHISLO OT 0 DO 23"

password = input("vvedite parol: ")
if password == "nnn111099":
    print("parol vernyi")
else:
    print("parol ne vernyi")


secret = 9
quess = int(input("Ygaday chislo:"))
if quess < secret:
    print("chislo malenkoe")
elif quess > secret:
    print("chislo bolshoe")
else:
    print("VY UGADALI POSDRAVLAU!!!")


a=int(input("vvedite pervoe chislo: "))
b=int(input("vvedite vtoroe chislo: "))
op = input("vvedite operaciyu (+, -, *, /): ")
if op == "+":
    print("rezultat:", a + b)
elif op == "-":
    print("rezultat:", a - b)
elif op == "*":
    print("rezultat:", a * b)   
elif op == "/":
    print("rezultat:", a / b)
else:
    print("neizvestnaya operaciya")        

SECRET = 90
ques = int(input("chislo"))
if ques < SECRET:
    print("malenkoe")
elif ques > SECRET:
    print("bolshoe")
else:
    print("ugadal!")







