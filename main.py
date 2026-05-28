from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import ScoreBoard

screen=Screen()
screen.setup(width=600,height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)
snake=Snake()
scoreboard=ScoreBoard()

screen.listen()
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right")
food=Food()


game_on=True
while game_on:
    screen.update()
    time.sleep(0.1)
    snake.move_snake()
    if snake.head.distance(food.position())<15:
        food.refresh()
        snake.extend()
        scoreboard.score+=1
        scoreboard.write_score()
    if snake.head.xcor()<-280 or snake.head.xcor()>280 or snake.head.ycor()<-280 or snake.head.ycor()>280:
        scoreboard.reset_scoreboard()
        snake.reset_snake()
    for body_part in snake.snake_body[1:]:
            if snake.head.distance(body_part)<10:
                scoreboard.reset_scoreboard()
                snake.reset_snake()
screen.exitonclick()