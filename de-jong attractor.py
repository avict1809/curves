import random
import math
from turtle import *

# De Jong attractor parameters (you can change these to get new patterns!)
a, b, c, d = 2.01, -2.53, 1.61, -0.33

speed(0)
bgcolor("black")
pensize(0)
color("cyan")

# Start point
x, y = 0, 0

penup()

for i in range(50000):
    new_x = math.sin(a * y) - math.cos(b * x)
    new_y = math.sin(c * x) - math.cos(d * y)

    # scaling for visibility
    goto(new_x * 150, new_y * 150)
    pendown()

    x, y = new_x, new_y

hideturtle()
done()
