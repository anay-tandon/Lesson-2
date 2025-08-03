import pgzrun
from random import randint

WIDTH = 300
HEIGHT = 300

def draw():
    r = 255
    g = 0
    b = randint(120, 255)

    rectangle_width = WIDTH
    rectangle_height = HEIGHT - 200

    for i in range(20):
        # Generates a rectangle
        rect = Rect((0,0), (rectangle_width, rectangle_height))
        # Changes the position of the rectangle - x/y coordinates
        rect.center = 150, 150
        # Draws the rectangle on screen with colours - a connection
        screen.draw.rect(rect, (r, g, b))

        r -= 10
        g += 10
        rectangle_width -= 10
        rectangle_height += 10

# Main function to run the game - this calls the draw function itself and runs the code and aids to display the rectangle on a screen!
pgzrun.go()
