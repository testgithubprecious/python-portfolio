from turtle import Turtle as t, Screen
import turtle
import random


is_game_on = False
screen = Screen()
turtle.setup(width=500, height=400)
user_bet = turtle.textinput(title = "Place your bet", prompt = "Which turtle will win the race? Enter a colour")
colours = ["red", "blue", "green", "black", "purple", "yellow"]
y_pos = [-70, -40, 10, 20, 50, 80]
turtles = []

for i in range(0, 6):
    new_turtle = t(shape="turtle")
    new_turtle.color(colours[i])
    new_turtle.penup()
    new_turtle.goto(x=-230,y=y_pos[i])
    turtles.append(new_turtle)

if user_bet:
    is_game_on = True

while is_game_on:
    for turtle in turtles:
        if turtle.xcor() > 230:
           is_game_on = False
           winning_color = turtle.pencolor()
           if winning_color == user_bet:
               print(f"You've won! The {winning_color} is the winner")
           else:
               print(f"You've lost! The {winning_color} is the winner")


        rand_distance = random.randint(0, 10)
        turtle.forward(rand_distance)

screen.exitonclick()