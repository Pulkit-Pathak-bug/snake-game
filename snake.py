import turtle as t
import random as r
import time as m
class snake:
    
    j=3
    screen=t.Screen()
    def __init__(self):
        self.segment=[]
        self.i=0
        self.createsnake()
    def createsnake(self):
        
        for tu in range (3,0,-1):
             self.addseg(tu)
           
    def addseg(self,tu):
            tu=t.Turtle("square")
            tu.color("white")
            tu.penup()
            m.sleep(0.5)
            tu.goto(self.i,0)
            self.i-=20
            self.segment.append(tu)
    def extend(self):
         self.addseg(self.segment[-1].position())

    def move(self):
            i=len(self.segment)
            for l in range(i-1,0,-1):
                oxcorh=self.segment[l-1].xcor()
                oycorh=self.segment[l-1].ycor()
                self.segment[l].goto(oxcorh,oycorh)
            self.segment[0].forward(20)
    def up(self):
        if self.segment[0].heading() != 270:  
             self.segment[0].setheading(90)
    def down(self):
         if self.segment[0].heading() !=90:
             self.segment[0].setheading(270)
    def left(self):
         if self.segment[0].heading() != 0:
             self.segment[0].setheading(180)
    def right(self):
         if self.segment[0].heading() !=180:
             self.segment[0].setheading(0)

         
