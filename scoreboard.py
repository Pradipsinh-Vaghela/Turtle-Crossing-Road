from turtle import Turtle

FONT = ("Courier", 24, "normal")
SCORE_POSITION = (-280,250)

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 1
        self.hideturtle()
        self.penup()
        self.color("black")
        self.goto(SCORE_POSITION)
        self.update_score_board()

    def update_score_board(self):
        self.clear()
        self.write(arg=f"Level:{self.level}", align="left", font=FONT)

    def level_up(self):
        self.level+=1
        self.update_score_board()

    def game_over(self):
        self.goto(0,0)
        self.write(arg="GAME OVER", align="center", font=FONT)
