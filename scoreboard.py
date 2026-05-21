from turtle import Turtle

class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.score=0
        self.hideturtle()
        self.color("white")
        self.penup()
        self.write_score()


    def game_over(self):
        self.goto(0,0)
        self.color("yellow")
        self.write(move=True,align="center",font=('Courier', 24, 'normal'),arg=f"GAME OVER")


    def write_score(self):
        self.clear()
        self.goto(0,250)
        self.write(move=True,align="center",font=('Courier', 24, 'normal'),arg=f"Score {self.score}")