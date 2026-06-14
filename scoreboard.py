import turtle as t
class Scoreboard(t.Turtle):
    def __init__(self):
        super().__init__()
        self.score=0
        self.color("white")
        self.penup()
        self.goto(0,270)
        self.hideturtle()
        self.write(f"Score:{self.score}",align="center",font=("Courier",24,"normal"))
        self.updatescoreboard()
    def updatescoreboard(self):
        self.write(f"Score:{self.score}",align="center",font=("Courier",24,"normal"))
    def increasescore(self):
        self.score+=1
        self.clear()
        self.updatescoreboard()
    def gameover(self):
        self.goto(0,0)
        self.write(f"game over",align="center",font=("Courier",30,"normal"))