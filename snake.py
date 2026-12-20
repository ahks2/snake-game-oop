from turtle import Turtle



class Snake():
    def __init__(self) -> None:
        self.segments = []
        self.Snake()
        
        
        self.head = self.segments[0]



    def add_body_part(self):
        bpart=Turtle()
        bpart.penup()
        bpart.shape("square")
        bpart.color("white")
        bpart.speed("fastest")
        if self.segments:
            bpart.goto(self.segments[-1].position())
        self.segments.append(bpart)
        return bpart 

    def Snake(self):
        head = self.add_body_part()
        body1 = self.add_body_part()
        body1.setpos(-20,0)
        body2 = self.add_body_part()
        body2.setpos(-40,0)

    def move(self):
        for seg_num in range(len(self.segments)-1,0,-1):
            new_x = self.segments[seg_num-1].xcor()
            new_y = self.segments[seg_num-1].ycor()
            self.segments[seg_num].goto(new_x,new_y)
        self.head.forward(20)
    
    def up(self):
        if self.head.heading()==270:
            pass
        else:
            self.head.setheading(90)
    
    def right(self):
        if self.head.heading()==180:
            pass
        else:
            self.head.setheading(0)

    def left(self):
        if self.head.heading()==0:
            pass
        else:
            self.head.setheading(180)

    def down(self):
        if self.head.heading()==90:
            pass
        else:
            self.head.setheading(270)

    def reset(self):
        for seg in self.segments:
            seg.goto(1000, 1000)
            seg.hideturtle()
        self.segments.clear()
        self.Snake()
        self.head = self.segments[0]
