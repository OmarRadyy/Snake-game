from turtle import Turtle

class Snake:
    def __init__(self):
        self.turtles = []
        self.positisons = [(-40,0), (-20,0), (0,0)]
        self.create_snake()
        self.head = self.turtles[-1]
    def create_snake(self):
        for i in range(len(self.positisons)):
            new_turtle = Turtle()
            new_turtle.shape('square')
            new_turtle.color('white')
            new_turtle.penup()
            new_turtle.goto(self.positisons[i])
            self.turtles.append(new_turtle)
    def move_snake(self):
        for i in range(len(self.turtles)-1):
            self.turtles[i].goto(self.turtles[i+1].pos())
        self.head.forward(25)
    
    def extend(self):
        new_segment = Turtle()
        new_segment.shape('square')
        new_segment.color('white')
        new_segment.penup()
        new_segment.goto(self.turtles[0].pos())
        self.turtles.insert(0,new_segment)
    
    
    
    def up(self):
        self.head.setheading(90)
    def right(self):
        self.head.setheading(0)
    def left(self):
        self.head.setheading(180)
    def down(self):
        self.head.setheading(270)
    