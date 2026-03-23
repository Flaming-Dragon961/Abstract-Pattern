from turtle import *

speed(20)
setup(800, 400)
penup()
goto(-400, 100)
pendown()

colour = input("What is the colour for the first square?")
colour2 = input("What is the colour for the second square?")
colour3 = input("What do you want the pattern's colour as?")

list_of_background_colours = []

for i in range(2):
    background = input("Enter a background colour (they will switch):")
    list_of_background_colours.append(background)

# Draws a square with square1 row1's background colour

def square1row1(colour):
    begin_fill()
    color(colour)
    for i in range(4):
        forward(100)
        left(90)
    end_fill()
    forward(100)

# Draws a square with square2 row1's background colour

def square2row1(colour2):
    begin_fill()
    color(colour2)
    for i in range(4):
        forward(100)
        left(90)
    end_fill()
    forward(100)

# Draws a square with square1 row2's background colour 

def square1row2(colour3):
    begin_fill()
    color(colour3)
    for i in range(4):
        forward(100)
        left(90)
    end_fill()
    forward(100)

# Makes the first pattern for the first row and first square

def pattern1row1(colour3, colour, colour2):
    begin_fill()
    color(colour3)
    circle(50)
    end_fill()
    begin_fill()
    color(colour)
    for i in range(4):
        left(90)
        forward(50)
    end_fill()
    pencolor(colour2)

# Makes the second pattern for the first row and second square

def pattern2row1(colour):
    penup()
    forward(100)
    left(90)
    forward(15)
    pendown()
    right(45)
    begin_fill()
    color(colour)
    for i in range(4):
        forward(50)
        left(90)
    end_fill()
    right(135)
    penup()
    forward(15)
    left(90)
    forward(100)
    pendown()

# Makes the third pattern for the first row and third square

def pattern3row1(colour3, colour):
    begin_fill()
    color(colour)
    circle(50)
    end_fill()
    left(90)
    begin_fill()
    color(colour3)
    for i in range(4):
        forward(50)
        right(90)
    end_fill()
    right(90)

# Makes the first pattern for the second row and first square

def pattern1row2(colour):
    begin_fill()
    color(colour)
    circle(50,180)
    end_fill()
    penup()
    for i in range(3):
        left(90)
        forward(100)
    left(90)
    pendown()
    begin_fill()
    color(colour)
    circle(50,180)
    end_fill()

# Makes the second pattern for the second row and second square

def pattern2row2(colour3):
    penup()
    for i in range(2):
        forward(100)
        left(90)
    pendown()
    begin_fill()
    color(colour3)
    circle(50,180)
    end_fill()

# Makes the third pattern for the second row and third square

def pattern3row2(colour):
    penup()
    for i in range(2):
        forward(100)
        left(90)
    begin_fill()
    color(colour)
    circle(50,180)
    end_fill()

# Makes all even rows

def even_rows(colour3, colour):
    for i in range(8):
        if i % 2 == 1:
            square1row1(colour) 
        else:
            square1row2(colour3)
    penup()
    backward(800)
    pendown()
    pattern1row2(colour)
    for i in range(3):
        pattern2row2(colour3)
        pattern3row2(colour)
    pattern2row2(colour3)

# Makes all odd rows

def odd_rows(colour, colour2, colour3):
    for i in range(4):
        square1row1(colour)
        square2row1(colour2)
    backward(750)
    for i in range(2):
        pattern1row1(colour3, colour, colour2)
        pattern2row1(colour)
        pattern3row1(colour, colour3)
        pattern2row1(colour)

# Traces all odd rows

def tracing_row1():
    penup()
    backward(850)
    pendown()
    pensize(3)
    pencolor("black")
    for i in range(8):
        for i in range(4):
            forward(100)
            left(90)
        forward(100)
    pensize(1)

# Traces all even rows

def tracing_row2():
    penup()
    backward(800)
    pendown()
    pensize(3)
    pencolor("black")
    for i in range(8):
        for i in range(4):
            forward(100)
            left(90)
        forward(100)
    pensize(1)

# Moves to the next row to start drawing

def nextrow():
    right(90)
    penup()
    forward(100)
    right(90)
    forward(800)
    right(180)
    pendown()


for i in range(4):
    if i % 2 == 1:
        bgcolor(list_of_background_colours[1])
        even_rows(colour3, colour)
        tracing_row2()
        nextrow()
    else:
        bgcolor(list_of_background_colours[0])
        odd_rows(colour, colour2, colour3)
        tracing_row1()
        nextrow()
    


exitonclick()