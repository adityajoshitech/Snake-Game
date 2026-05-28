from turtle import Turtle

class Snake:
    def __init__(self):
        self.snake_body = []
        self.create_snake()
        self.head=self.snake_body[0]

    def create_snake(self):
            x=0
            y=0
            for i in range(3):
                self.add_body_part((x,y))
                self.snake_body[0].color("red")
                x -= 20
            self.head=self.snake_body[0]

    def add_body_part(self,position):
        snake_body_part = Turtle("square")
        snake_body_part.penup()
        snake_body_part.goto(position)
        snake_body_part.color("white")
        self.snake_body.append(snake_body_part)

    def extend(self):
        self.add_body_part(self.snake_body[-1].position())

    def move_snake(self):
            for i in range(len(self.snake_body) - 1, 0, -1):
                x_cor = self.snake_body[i - 1].xcor()
                y_cor = self.snake_body[i - 1].ycor()
                self.snake_body[i].goto(x_cor, y_cor)
            self.head.forward(20)

    def up(self):
        if self.head.heading()!=270:
            self.head.setheading(90)

    def down(self):
        if self.head.heading() != 90:
            self.head.setheading(270)

    def left(self):
        if self.head.heading() != 0:
            self.head.setheading(180)

    def right(self):
        if self.head.heading() != 180:
            self.head.setheading(0)

    def reset_snake(self):
        for part in self.snake_body:
            part.hideturtle()
        self.snake_body.clear()
        self.create_snake()
