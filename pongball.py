from turtle import Turtle
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.x_move = 20
        self.y_move = 20
        self.shape("circle")
        self.color("red")
        self.shapesize(stretch_wid=1, stretch_len=1)
        self.penup()
        self.goto(0,0)
        
    def rebound_collision(self):
        print(f'current x-coordinates:{self.xcor()},current y_coordinates:{self.ycor()}')
        if self.ycor()<=-280:
            self.y_move*=-1
        elif self.ycor()>=280:
            self.y_move*=-1
           
    def ball_move(self):
        x_old=self.xcor()
        x_new=x_old +self.x_move
        y_old=self.ycor()
        y_new=y_old +self.y_move
        self.goto(x_new,y_new)
            
    def reset_ball(self):
        self.goto(0, 0)
        self.x_move*=-1
    def ball_paddle_collision(self,paddle):
        self.distance(paddle)
        #determine where x and y paddle are
        if paddle.xcor() > 0 and self.x_move > 0 and self.distance(paddle) < 50:
            self.x_move *= -1
            #Paddle position: Is the paddle on the left or right side? (paddle.xcor())
            #Ball direction: Is the ball moving towards that paddle? (self.x_move > 0 or < 0)
            #Distance: Is the ball close enough to the paddle to trigger a collision? (self.distance(paddle) < 50)

        elif paddle.xcor() < 0 and self.x_move < 0 and self.distance(paddle) < 50:
            self.x_move *= -1
        
        
            

        