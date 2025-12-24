import sys
from time import sleep

def hide_cursor():
    """Скрыть курсор в терминале."""
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()

def show_cursor():
    """Показать курсор в терминале."""
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()

def printLyrics():
    lines = [
        ("I wanna da-", 0.06),
        ("I wanna dance in the lights",0.05),
        ("I wanna ro-",0.07),
        ("I wanna rock your body", 0.08),
        ("I wanna go",0.08),
        ("I wanna go for a ride",0.068),
        ("Hop in the music and",0.07),
        ("Rock your body",0.08),
        ("Rock that body",0.069),
        ("come on,come on", 0.035),
        ("Rock that body", 0.05), 
        ("(Rock your body)", 0.03), 
        ("Rock that body", 0.049), 
        ("come on, come on", 0.035), 
        ("Rock that body", 0.08),
    ]

    delays = [0.2, 1 , 0.2, 1 , 0.2, 0.8 , 0.2 , 0.5 , 0.18, 0.1 , 0.15 , 0.3, 0.3, 0.1 , 5]

    hide_cursor()
    try:
        for i, (line, char_delay) in enumerate(lines):
            for char in line:
                print(char, end='')
                sys.stdout.flush()
                sleep(char_delay)   
            print()
            sleep(delays[i])
    finally:
        show_cursor()

printLyrics()







import random
while True:
    com = int(input("vashe chislo: "))
    if com == 1:
        num = random.randint(1,7)
        print(num)
    elif com == 2:
        print("game over")
        break

    
    
import random
print(f"random chislo: {random.randint(1, 7)}")
