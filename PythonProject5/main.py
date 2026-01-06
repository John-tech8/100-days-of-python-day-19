from turtle import Turtle, Screen

is_on=False

screen=Screen()
screen.setup(width=500,height=400)
user_bet=screen.textinput(title="Make your bet",prompt="Which turtle will win the race? Enter a color:")
colors=["red","green","blue","pink","yellow","purple"]
y_positions=[100,0,50,-50,150]
all_turtles=["tim","ram","som","rose","lax","jose"]



tim=Turtle()
tim.penup()
tim.shape("turtle")
tim.color("red")
tim.goto(-230,100)

ram=Turtle()
ram.penup()
ram.shape("turtle")
ram.color("blue")
ram.goto(-230,50)

som=Turtle()
som.penup()
som.shape("turtle")
som.color("yellow")
som.goto(-230,150)

rose=Turtle()
rose.penup()
rose.shape("turtle")
rose.color("green")
rose.goto(-230,0)

jose=Turtle()
jose.penup()
jose.shape("turtle")
jose.color("purple")
jose.goto(-230,-100)


lax=Turtle()
lax.penup()
lax.shape("turtle")
lax.color("pink")
lax.goto(-230,-50)



if user_bet:
    is_on=True

while is_on:

    for turtle in all_turtles:
        if turtle.xcor()>230:
            is_on=False
            winning_color=turtle.pencolor()
            if winning_color==user_bet:
                print(f"You've won , {winning_color} turtle is the winner")
            else:
                print(f"You've losdt, {winning_color} turtle is the winner")