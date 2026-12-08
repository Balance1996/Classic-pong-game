from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color("white")
        self.l_score=0
        self.r_score=0
        self.display_score()
    
    def display_score(self):
        ALIGNMENT="center"
        style=("courier",20)
        self.clear() #clear score that could override
        self.goto(-280,0)
        self.write(f"score: {self.l_score}",align=ALIGNMENT,font=style) 
        self.goto(280,0)
        self.write(f"score: {self.r_score}",align=ALIGNMENT,font=style)
    def scoretrack(self,player):
        if player=="left":
            self.l_score+=1
            self.display_score()
        elif player=="right":
            self.r_score+=1
            self.display_score()
    def is_gameover(self):
        if self.l_score>=10 or self.r_score>=10:
            return True
        return False

            
        
    