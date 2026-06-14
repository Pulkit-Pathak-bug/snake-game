import turtle as t
import random as r
import time as m
import snake as s
import food as f
import scoreboard as u
screen=t.Screen()
screen.setup(600,600)
screen.bgcolor("black")
screen.tracer(0)
i=0
sa=s.snake()
food=f.Food()
score=u.Scoreboard()
screen.listen()
screen.onkey(sa.up,"Up")
screen.onkey(sa.down,"Down")
screen.onkey(sa.left,"Left")
screen.onkey(sa.right,"Right")
is_game_on=True
while is_game_on:       
    screen.update()
    m.sleep(0.08)
    sa.move()
    if sa.segment[0].distance(food)<15:
        food.refresh()
        sa.extend()
        score.increasescore()
    if sa.segment[0].xcor()>280  or sa.segment[0].xcor()<-280  or sa.segment[0].ycor()>280  or sa.segment[0].ycor()<-280 :
        is_game_on=False 
        score.gameover()
    for segmen in sa.segment[1:]:
        if  sa.segment[0].distance(segmen)<15:
            is_game_on=False 
            score.gameover()      

        





screen.exitonclick()