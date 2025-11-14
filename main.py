from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time

window = Screen()
window.bgcolor('black')

window.title("𝕂𝕚𝕟𝕘")
window.setup(800,800)
window.tracer(0)

omar = Snake()
food = Food()
score = Scoreboard()

value = True
while value:
    omar.move_snake()
    window.update()
    time.sleep(0.1)
    window.listen()  
    window.onkey(omar.up, 'Up')
    window.onkey(omar.down, 'Down')
    window.onkey(omar.left, 'Left')
    window.onkey(omar.right, 'Right')
    if omar.head.distance(food) < 15:
        food.appear()
        omar.extend()
        score.increase_score()
    if omar.head.xcor() > 370 or omar.head.xcor() < -370 or omar.head.ycor() > 370 or omar.head.ycor() < -370:
        value = False
        score.game_over()

    for segment in omar.turtles[:-1]:
        if omar.head.distance(segment) < 10:
            value = False
            score.game_over()









window.exitonclick()