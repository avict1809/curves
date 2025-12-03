import math
from turtle import *

speed(0)
bgcolor("black")
color("cyan")
pensize(2)

def butterfly(t):
    x = math.sin(t) * (math.e**math.cos(t) - 2*math.cos(4*t) - math.sin(t/12)**5)
    y = math.cos(t) * (math.e**math.cos(t) - 2*math.cos(4*t) - math.sin(t/12)**5)
    return x, y

scale = 50  # adjust size

penup()
for i in range(0, 5000):
    t = i / 50
    x, y = butterfly(t)
    goto(x * scale, y * scale)
    pendown()

hideturtle()
done()
