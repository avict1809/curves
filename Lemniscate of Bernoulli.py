import math
from turtle import *

speed(0)
bgcolor("black")
color("cyan")
pensize(2)

a = 200  # size factor

penup()

# Parametric Lemniscate
for i in range(0, 628):
    t = i / 100  # 0 to 2π
    x = a * math.cos(t) / (1 + math.sin(t)**2)
    y = a * math.cos(t) * math.sin(t) / (1 + math.sin(t)**2)
    goto(x, y)
    pendown()

hideturtle()
done()
