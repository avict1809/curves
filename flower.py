import turtle
import random

# Setup screen
screen = turtle.Screen()
screen.bgcolor("black")

# Create turtle
t = turtle.Turtle()
t.speed(0)
t.width(3)

colors = ["red", "yellow", "lime", "cyan", "blue", "magenta"]

# Draw spiral
for i in range(300):
    t.color(random.choice(colors))
    t.forward(i * 2)
    t.right(121)  # change angle for different patterns

turtle.done()
