import math
from turtle import *

speed(0)
bgcolor("black")
color("magenta")
pensize(2)

a = 200  # size factor

penup()

# Astroid parametric equations
for i in range(0, 628):  # 0 to 2π
    t = i / 100
    x = a * math.cos(t)**3
    y = a * math.sin(t)**3
    goto(x, y)
    pendown()

hideturtle()
done()
