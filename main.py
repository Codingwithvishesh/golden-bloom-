import turtle
import recorder

t = turtle.Turtle()
s = turtle.Screen()
s.bgcolor("black")
t.hideturtle()
t.speed(0)
t.pensize(2)
turtle.tracer(3)
recorder.start("golden_circle_bloom", every=1, zoom=2.4, center=(0, -2))

for i in range(200):
    t.pencolor("white" if i % 2 == 0 else "#ffd166")
    t.forward(i)
    t.right(144)
    t.circle(i / 3)
    t.right(20)

recorder.stop()
turtle.done()
