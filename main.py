from myFunctions import *
turtle.tracer(0)

turtle.colormode(255)
from random import randint
bgcolor = (0, 0, 30)
turtle.bgcolor(bgcolor)

r = 0
g = 0
b = 30

jump(0, -2000)
for times in range(90):
    circle(950-times, (r+times * 2,g+times,b),(r+times * 2,g+times,b))

bob.pensize(5)

for times in range(123):
    r = randint(220, 245)
    g = randint(220, 245)
    b = randint(220, 245)
    c = (r, g, b)
    dist = randint(11,15)
    bob.color(c)
    x = randint(-450, 450)
    y = randint(-450, 450)
    star(dist)
    angle = randint(30,50)
    jump(x,y)
    bob.left(angle)

home()
circle(110, "white", "white")
jump(-45, 45)
circle(110, bgcolor, bgcolor)
bob.pensize(23)
bob.pencolor("yellow")
jump(-60, 125)
star(70)

jump(0, -1850)
r = 0
g = 150
b = 0

for times in range(70):
    circle(800-times, (r,g-times * 2,b),(r,g-times * 2,b))
