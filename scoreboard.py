from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self) :
        super().__init__()
        self.score = 0
        with open(file="C:/Users/RYCOM10818/Desktop/highscore.txt",mode="r") as file:
            self.high_score = int(file.read())
        self.penup()
        self.color("white")
        self.hideturtle()
        self.setpos(0,260)
    
    def update_scoreboard(self):
        self.clear()       
        self.write(f"score: {self.score} highscore:{self.high_score}",move=False, align='center', font=('Arial', 20, 'bold'))

    def reset(self):
        if self.score>self.high_score:
            self.high_score=self.score
            with open(file="../../../Desktop/highscore.txt",mode="w") as file :
                file.write(str(self.high_score))
        self.score = 0
        self.update_scoreboard()

    def increse_score(self):
        self.score +=1
        self.update_scoreboard()

    # def game_over(self):
    #     # self.clear()
    #     self.setpos(0,0)
    #     self.write(f"Game Over!", move=False, align='center', font=('Arial', 20, 'bold'))
