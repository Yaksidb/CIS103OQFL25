from turtle import *

# basic face dimensions
HEAD_RADIUS   = 200
EYE_RADIUS    = 40
MOUTH_WIDTH   = 200
MOUTH_HEIGHT  = 25


def setup_window():
    """Configure the drawing window and turtle appearance."""
    setup(width=800, height=800)
    bgcolor('white')
    shape('arrow')
    speed(4)


def draw_head():
    """Draw the large circular outline for the head."""
    penup()
    goto(0, -HEAD_RADIUS)
    pencolor('green')
    pensize(3)
    pendown()
    circle(HEAD_RADIUS)


def draw_eye(x, y, color):
    """Draw a filled circular eye at (x, y)."""
    penup()
    goto(x, y)
    pencolor(color)
    fillcolor(color)
    pendown()
    begin_fill()
    circle(EYE_RADIUS)
    end_fill()


def draw_mouth():
    """Draw the rectangular yellow mouth."""
    penup()
    goto(-MOUTH_WIDTH // 2, -40)
    pencolor('yellow')
    fillcolor('yellow')
    pensize(1)
    pendown()
    begin_fill()
    for _ in range(2):
        forward(MOUTH_WIDTH)
        right(90)
        forward(MOUTH_HEIGHT)
        right(90)
    end_fill()


def draw_triangle():
    """Draw the black upside-down triangle outline."""
    penup()
    goto(-60, -140)
    pencolor('black')
    pensize(12)
    pendown()

    goto(60, -140)
    goto(0, -220)
    goto(-60, -140)


def main():
    setup_window()
    draw_head()
    draw_eye(-80, 80, 'red')     # left eye
    draw_eye(80, 80, 'blue')     # right eye
    draw_mouth()
    draw_triangle()
    # window stays open until closed by the user


main()
