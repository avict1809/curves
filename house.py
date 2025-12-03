import turtle
import time

# Setup screen
screen = turtle.Screen()
screen.bgcolor("skyblue")

t = turtle.Turtle()
t.speed(3)        # Slow speed for visible animation
t.width(3)

# Helper: move without drawing
def jump(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

# Draw ground
jump(-300, -150)
t.color("forestgreen")
t.forward(600)

# Draw house base
jump(-100, -150)
t.color("sienna")
t.begin_fill()
for _ in range(4):
    t.forward(200)
    t.left(90)
t.end_fill()

# Door
jump(-20, -150)
t.color("peru")
t.begin_fill()
t.left(90)
t.forward(80)
t.right(90)
t.forward(40)
t.right(90)
t.forward(80)
t.end_fill()

# Left window
jump(-80, -50)
t.color("lightyellow")
t.begin_fill()
for _ in range(4):
    t.forward(40)
    t.left(90)
t.end_fill()

# Right window
jump(40, -50)
t.begin_fill()
for _ in range(4):
    t.forward(40)
    t.left(90)
t.end_fill()

# Roof
jump(-130, 50)
t.color("firebrick")
t.begin_fill()
t.setheading(0)
t.forward(260)
t.left(135)
t.forward(185)
t.left(90)
t.forward(185)
t.end_fill()

# Sun animation
jump(150, 150)
t.color("yellow")
t.begin_fill()
t.circle(40)
t.end_fill()

# Sun rays animation
# for _ in range(12):
#     t.penup()
#     t.forward(60)
#     t.pendown()
#     t.forward(25)
#     t.penup()
#     t.backward(85)
#     t.right(30)

t.hideturtle()
turtle.done()
