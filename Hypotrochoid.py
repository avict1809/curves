import math
from turtle import *

speed(0)
bgcolor("black")
color("lime")
pensize(2)

# Hypotrochoid parameters
R = 200   # big circle radius
r = 65    # small rolling circle radius
d = 130   # distance from center of small circle

penup()

for i in range(5000):
    t = i / 20
    x = (R - r) * math.cos(t) + d * math.cos(((R - r) / r) * t)
    y = (R - r) * math.sin(t) - d * math.sin(((R - r) / r) * t)
    goto(x, y)
    pendown()

hideturtle()
done()
