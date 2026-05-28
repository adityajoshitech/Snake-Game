from turtle import Turtle
FILE_PATH="../../OneDrive/Desktop/data.txt"

class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.score=0
        self.high_score=""
        self.read_highscore()
        self.hideturtle()
        self.color("white")
        self.penup()
        self.write_score()

    def read_highscore(self):
        with open(FILE_PATH,"r") as high_score_file:
            self.high_score=high_score_file.read()

    def reset_scoreboard(self):
        if self.score>int(self.high_score):
            with open(FILE_PATH,"w") as high_score_file:
                high_score_file.write(f"{self.score}")
            self.read_highscore()
        self.score=0
        self.write_score()

    def write_score(self):
        self.clear()
        self.goto(0,250)
        self.write(move=True,align="center",font=('Courier', 24, 'normal'),arg=f"Score {self.score}, High Score {self.high_score}")