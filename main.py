from turtle import Screen
from Food_class import Food
from snake import Snake
from scoreboard import Scoreboard
import time
screen = Screen()
screen.setup(width=600,height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)
screen.listen()

snake = Snake()
screen.onkey(snake.left,"a")
screen.onkey(snake.up,"w")
screen.onkey(snake.down,"s")
screen.onkey(snake.right, "d")

food=Food()
scoreboard = Scoreboard()

game = True

while game :
    scoreboard.clear()
    scoreboard.update_scoreboard()
    screen.update()
    time.sleep(0.1)
    snake.move()

    if snake.head.distance(food) < 15:
        snake.add_body_part()
        food.refresh()
        scoreboard.score+=1

    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        scoreboard.reset()
        snake.reset()
        # break
        # game = False
     
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) <10:
            scoreboard.reset()
            snake.reset()
            # break
            # game = False

screen.exitonclick()
