from turtle import Turtle,Screen

tim=Turtle()
screen=Screen()


def main():
    tim.forward(10)

def back():
    tim.back(10)

def counter_clockwise():
    tim.left(90)

def clockwise():
    tim.right(90)

def clear():
    tim.clear()


screen.listen()
screen.onkey(key='w' ,fun=main)
screen.onkey(key='s',fun=back)
screen.onkey(key='a',fun=counter_clockwise)
screen.onkey(key='d',fun=clockwise)
screen.onkey(key='c',fun=clear)




screen.exitonclick()