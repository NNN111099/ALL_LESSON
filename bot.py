import turtle 
import math

t = turtle.Turtle()
t.speed(0)
t.color("red")
turtle.bgcolor("black")

def corazon(a): 
    s = 16 * math.sin(a) ** 3
    d = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
    return s, d

t.penup()
for i in range(20):
    t.goto(0, 0)   # исправлено
    t.pendown()
    for n in range(0, 100, 2):
        x, y = corazon(n / 10)
        t.goto(x * i, y * i)
    t.penup()

t.hideturtle()     # исправлено
turtle.done()
