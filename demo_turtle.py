# ==============================
# demo_turtle.py — Bandera dominicana simplificada
# Capítulo 12: módulo turtle
# ==============================

import turtle


def rectangulo(t, ancho, alto, color):
    t.fillcolor(color)
    t.begin_fill()
    for largo in [ancho, alto, ancho, alto]:
        t.forward(largo)
        t.left(90)
    t.end_fill()


screen = turtle.Screen()
screen.title("Bandera Dominicana")
screen.bgcolor("white")
screen.setup(500, 400)

t = turtle.Turtle()
t.speed(0)
t.penup()

W, H = 200, 150   # mitad del ancho y alto de cada cuadrante

# Cuadrante superior izquierdo — azul
t.goto(-W, 0)
t.pendown()
rectangulo(t, W, H, "#002D62")

# Cuadrante superior derecho — rojo
t.penup()
t.goto(0, 0)
t.pendown()
rectangulo(t, W, H, "#CE1126")

# Cuadrante inferior derecho — azul
t.penup()
t.goto(0, -H)
t.pendown()
rectangulo(t, W, H, "#002D62")

# Cuadrante inferior izquierdo — rojo
t.penup()
t.goto(-W, -H)
t.pendown()
rectangulo(t, W, H, "#CE1126")

# Cruz blanca
t.penup()
t.goto(-W, 0)
t.pendown()
t.color("white")
t.width(30)
t.forward(2 * W)             # línea horizontal

t.penup()
t.goto(0, H)
t.pendown()
t.setheading(270)
t.forward(2 * H)             # línea vertical

t.hideturtle()
turtle.done()
