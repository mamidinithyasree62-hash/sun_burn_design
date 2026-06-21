import turtle

t=turtle.Turtle()
s=turtle.Screen()
s.bgcolor("black")
t.speed(0)

colors=["red","yellow","orange","white","blue","green"]

for i in range(360):
    t.color(colors[i%5])
    t.circle(140)
    t.left(1)

turtle.done()
 

