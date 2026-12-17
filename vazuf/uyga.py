import turtle

screen = turtle.Screen()
screen.bgcolor("#0000FF")  # Yoki oʻzingiz xohlagan rang nomi: "blue", "#1a1a2e" va hk.

t = turtle.Turtle()
t.speed(3)

t.penup()
t.goto(-50,-70)
t.down()
t.color("white")
t.begin_fill()
t.circle(70)
t.end_fill()


t.penup()
t.goto(105,-70)
t.down()
t.color("white")
t.begin_fill()
t.circle(70)
t.end_fill()
t.color("white")


t.penup()
t.goto(30,60)
t.down()
t.begin_fill()
t.circle(70)
t.end_fill()




