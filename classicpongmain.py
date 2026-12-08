from turtle import Screen
from scoreboardpong import Scoreboard
from pongball import Ball
from paddle import Barrier
import time
screen=Screen()
screen.setup(width=800, height=600)
screen.title("Classic pong game")
screen.bgcolor("black")
screen.tracer(0)
left_barrier=Barrier(-380)
right_barrier=Barrier(380)
print(left_barrier.position())
print(right_barrier.position())

the_ball=Ball()
displayer=Scoreboard()
screen.listen()
screen.onkey(left_barrier.paddle_up,"w")
screen.onkey(left_barrier.paddle_down,"s")

not_gameover=True
while not_gameover:
    time.sleep(0.05)
    player=None
    the_ball.ball_move()
    the_ball.rebound_collision()
    the_ball.ball_paddle_collision(left_barrier)
    the_ball.ball_paddle_collision(right_barrier)
    right_barrier.cpu_paddle(the_ball)
    if the_ball.xcor() > 380:
        player = "left"
    elif the_ball.xcor() < -380:
        player = "right"

    if player:
        displayer.scoretrack(player)
        the_ball.reset_ball()
        right_barrier.change_cpu_speed()
    if displayer.is_gameover():
        if displayer.l_score>=10:
            print("Left player wins.")
        elif displayer.r_score>=10:
            print("Right player wins.")
        not_gameover=False
    screen.update()
        
        