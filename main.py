import turtle
import time
import random
WIDTH = 500
HEIGHT = 500
COLORS = ["red","blue","green","lime","orange","yellow","black","pink","purple","grey"]
def get_number_of_racers():
    while True:
        racers = input("Enter number of turtles between 2 and 10: ")
        if racers.isdigit():
            if int(racers)<=10 and int(racers)>=2:
                return int(racers)
            else:
                print(f"{racers} must be in diaposon between 2 and 10.")
                continue
        else:
            print(f"{racers} is not a number.")
            continue
    
def init_turtle():
    screen = turtle.Screen()
    screen.setup(WIDTH,HEIGHT)
    screen.title('Turtle races')

def create_turtle(colors):
    turtles = []
    spacing = WIDTH//(len(colors)+1)
    for number,color in enumerate(colors):
        racer = turtle.Turtle()
        racer.color(color)
        racer.shape("turtle")
        racer.penup()
        racer.left(90)
        racer.setpos(-WIDTH//2+(number+1)*spacing,-HEIGHT//2+20)
        racer.pendown()
        turtles.append(racer)
    return turtles


def race(colors):
    turtles = create_turtle(colors)
    while True:
        for racer in turtles:
            distance = random.randrange(1,20)
            racer.forward(distance)
            x,y = racer.pos()
            if y>=HEIGHT//2-10:
                return colors[turtles.index(racer)]
            

turtles = get_number_of_racers()
init_turtle()
random.shuffle(COLORS)
colors = COLORS[:turtles]
print(f"{race(colors)} turtle won!")
time.sleep(2)
