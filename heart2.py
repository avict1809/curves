import math
from turtle import *

# Your heart formulas
def heart_x(k):
    return 15 * math.sin(k)**3

def heart_y(k):
    return (12*math.cos(k)
            - 5*math.cos(2*k)
            - 2*math.cos(3*k)
            - math.cos(4*k))

speed(0)
bgcolor('black')
pensize(2)

colors = ["red", "magenta", "hotpink", "violet"]

# Draw one large heart
def draw_big_heart(angle):
    color(colors[angle % len(colors)])
    setheading(angle * 10)  # rotation for mandala

    scale = 20  # << THIS MAKES IT BIG LIKE YOURS

    penup()
    goto(heart_x(0) * scale, heart_y(0) * scale)
    pendown()

    for i in range(0, 628):
        k = i / 10
        x = heart_x(k) * scale
        y = heart_y(k) * scale
        goto(x, y)

# More hearts = denser mandala
for angle in range(24):   # 24 big hearts around circle
    draw_big_heart(angle)

hideturtle()
done()
