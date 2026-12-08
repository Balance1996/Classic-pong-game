from turtle import Turtle
import random
class Barrier(Turtle):
    def __init__(self,x_position):
            super().__init__()
            self.pixel_speed=[10,20,30,40,50]
            self.cpu_speed=random.choice(self.pixel_speed)
            self.shape("square")
            self.color("white")
            self.shapesize(stretch_len=1, stretch_wid=5)
            self.penup()
            self.goto(x_position,0)

    def paddle_up(self):
        y_new=self.ycor() + 50
        if self.within_boundary(y_new):
            self.goto(self.xcor(),y_new)
            
    def paddle_down(self):
        y_new = self.ycor() - 50
        if self.within_boundary(y_new):
            self.goto(self.xcor(), y_new)
            
    def cpu_paddle_up(self):
        y_new=self.ycor() + self.cpu_speed
        if self.within_boundary(y_new):
            self.goto(self.xcor(),y_new)
            
    def cpu_paddle_down(self):
        y_new = self.ycor() - self.cpu_speed
        if self.within_boundary(y_new):
            self.goto(self.xcor(), y_new)
            
    def within_boundary(self,y_new):
        return -260<=y_new<=260
    def cpu_paddle(self, ball):
        if ball.ycor()>self.ycor()+10:
            self.cpu_paddle_up()
        elif ball.ycor()<self.ycor()-10:
            self.cpu_paddle_down()
    def change_cpu_speed(self):
         self.cpu_speed = random.choice(self.pixel_speed)
        
                