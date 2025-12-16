# Extracting colors from image using colorgram module

# import colorgram

# colors = colorgram.extract('img.jpg', 30)
# rgb_colors = []

# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     rgb_colors.append((r, g, b))    

# print(rgb_colors)


# color_list = [(202, 164, 110), (149, 75, 50), (222, 201, 136), (53, 93, 123), (170, 154, 41), (138, 31, 20), (134, 163, 184), (197, 92, 73), (47, 121, 86), (73, 43, 35), (145, 178, 149), (14, 98, 70), (232, 176, 165), (160, 142, 158), (54, 45, 50), (101, 75, 77), (183, 205, 171), (36, 60, 74), (19, 86, 89), (208, 132, 106), (133, 163, 162), (91, 110, 112), (200, 170, 178), (132, 56, 57), (61, 74, 85)]


# Creating Hirst Painting using turtle module

from turtle import Turtle as t, Screen
import random
import turtle


turtle.colormode(255)
timmy = t()
color_list = [(202, 164, 110), (149, 75, 50), (222, 201, 136), (53, 93, 123), (170, 154, 41), (138, 31, 20), (134, 163, 184), (197, 92, 73), (47, 121, 86), (73, 43, 35), (145, 178, 149), (14, 98, 70), (232, 176, 165), (160, 142, 158), (54, 45, 50), (101, 75, 77), (183, 205, 171), (36, 60, 74), (19, 86, 89), (208, 132, 106), (133, 163, 162), (91, 110, 112), (200, 170, 178), (132, 56, 57), (61, 74, 85)]
timmy.penup()
timmy.hideturtle()
timmy.speed("fastest")
timmy.setheading(225)
timmy.forward(300)
timmy.setheading(0)


num_of_dots = 100

for dots in range(1, num_of_dots + 1):
    timmy.dot(20, random.choice(color_list))
    timmy.forward(50)

    if dots % 10 == 0:
        timmy.setheading(90)
        timmy.forward(50)
        timmy.setheading(180)
        timmy.forward(500)
        timmy.setheading(0)



screen = Screen()
screen.exitonclick()