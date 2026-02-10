
import turtle as trtl

painter = trtl.Turtle()
wn = trtl.Screen()

painter.speed(0.01) #sets the pen speed


# paint the sand first
painter.penup()
painter.goto(-510,-350)
painter.pensize(200) # pen thickness
painter.pencolor("PeachPuff3") # sand color
painter.pendown()
painter.begin_fill()
painter.pendown()
painter.forward(1020)


road = trtl.Turtle() # turtle for the road
road.speed(0.01) # changes how fast the road is made
# paint the asphalt of the road dark blue
road.penup()
road.goto(-510,-150)
road.pensize(250)
road.pencolor("slate gray")
road.pendown()
road.begin_fill()
road.pendown()
road.forward(1020)

 # paint the lines of the road white
road.penup()
color = "white"
xvalue = -500
road.pencolor("white")
road.pensize(15)
for i in range(7): # iteration
    road.goto(xvalue, -150)
    road.pendown()
    road.forward(100)
    road.penup()
    xvalue = xvalue + 150
road.penup()

# SKY
wn.bgcolor("lightsalmon") # maybe change to a gif of a background sunset

# START OF MOUNTAINS
mountain = trtl.Turtle() #turtle for the mountains
mountain.speed(0.01) #manages how fast the mountains are made

# make the mountains
mountain.penup()
mountain.goto(-510, 20) # where the mountains will start
mountain.color("gray20") # mountain outline
mountain.pensize(10) # pensize
mountain.fillcolor("gray20") # mountain color


# The "Map" of the mountains
# makes a table telling it to do a Left Angle, Up Distance, Right Angle, Down Distance)
peaks = [
 (60, 250, 120, 110),  # Peak of Mountain 1
 (100, 60, 80, 100),   # Peak of Mountain 2
 (100, 100, 110, 30),  # Peak of Mountain 3
 (100, 58, 110, 150),  # Peak of Mountain 4
 (90, 200, 90, 67),    # Peak of Mountain 5
 (97, 30, 80, 20),     # Peak of Mountain 6
 (95, 90, 95, 40),     # Peak of Mountain 7
 (100, 40, 115, 200),  # Peak of Mountain 8
 (90, 20, 80, 80) ]    # Peak of  Mountain 9

mountain.begin_fill()
mountain.pendown() # fills the mountain peaks


# This loop draws all 9 mountains automatically
for left_ang, up, right_ang, down in peaks: # varaibles for each command - moving left, moving forward, moving right, moving down
  mountain.left(left_ang)
  mountain.forward(up)
  mountain.right(right_ang)
  mountain.forward(down)


# Finishing the base of the mountain
mountain.right(42)
mountain.forward(30)
mountain.right(90)
mountain.forward(1050)
mountain.right(90)
mountain.forward(45)
mountain.end_fill()
mountain.hideturtle()


# DRAW THE SUN
painter.penup() 
painter.goto(-450, 275)
painter.shape("circle") # sun shape
painter.turtlesize(10) # sun size
painter.pencolor("gold") # sun color
painter.fillcolor("gold")
start_x = -450
sun_height = 275
painter.goto(start_x, sun_height) #where the sun starts


wn.addshape("car_image.gif")
car = trtl.Turtle()


#draws a car
car.penup()
car.goto(600,-50)
car.shape("car_image.gif") # this will be changed to a car
car.pencolor("SeaGreen3") # color of the turtle
car.turtlesize(3)
car.setheading(180)
car.fillcolor("SeaGreen3")
startcar = 600
starty = -50
car.goto(startcar, starty)


#sets speeds
sun_speed = .01 #sun speed
car_speed = .3  # car speed


trtl.tracer(False) # makes the animation smooth, captures turtle and updates it immediately indivudally


while True:
 painter.setx(painter.xcor() + sun_speed)   # Move sun right
 car.setx(car.xcor() - car_speed) # Move car left
 if painter.xcor() > 600: # Reset sun if off-screen
  painter.goto(start_x, sun_height)
 if car.xcor() < -800: # Reset car if off-screen
  car.hideturtle()          # hide while resetting
  car.goto(startcar, starty) # teleport back to start pos
  car.showturtle()          # show car again


    # Update the screen once per loop
 trtl.update()
