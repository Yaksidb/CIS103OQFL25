from graphics import *

def main():
    win = GraphWin("Face Graphic", 500, 500)
    win.setBackground("white")

    # Big circle face
    face = Circle(Point(250, 250), 200)
    face.setOutline("green")
    face.setWidth(3)
    face.draw(win)

    # Eyes
    eye1 = Circle(Point(180, 180), 40)
    eye1.setFill("red")
    eye1.draw(win)

    eye2 = Circle(Point(320, 180), 40)
    eye2.setFill("blue")
    eye2.draw(win)

    # Mouth (rectangle)
    mouth = Rectangle(Point(200, 300), Point(300, 320))
    mouth.setFill("yellow")
    mouth.draw(win)

    # Triangle (polygon)
    tri = Polygon(Point(225, 350), Point(275, 350), Point(250, 400))
    tri.setFill("black")
    tri.draw(win)

    win.getMouse()
    win.close()

main()
