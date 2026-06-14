import turtle as t
import random as r
class Food(t.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.shapesize(0.5,0.5)
        self.color("blue")
        self.speed("fastest")
        self.refresh()       
    def refresh(self):
        self.goto(r.randint(-280,280),r.randint(-280,280))