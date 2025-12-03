import turtle
import random

# Screen
screen = turtle.Screen()
screen.bgcolor("black")

# Turtle
t = turtle.Turtle()
t.speed(0)
t.width(2)

colors = ["red", "orange", "yellow", "lime", "cyan", "blue", "magenta"]

# Function to draw a petal shape
def petal():
    for i in range(40):
        t.color(random.choice(colors))
        t.forward(3)
        t.left(3)

# Draw mandala
for i in range(60):       # number of petals
    petal()
    t.left(6)             # rotate around center

turtle.done()
