from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

LEFT_CIRCLE_X = 310
LEFT_CIRCLE_Y = 430
CIRCLE_RADIUS = 90

RIGHT_CIRCLE_X = 490
RIGHT_CIRCLE_Y = 430

HEART_BOTTOM_X = 400
HEART_BOTTOM_Y = 150

LEFT_LINE_START_X = 220  
LEFT_LINE_START_Y = 430

RIGHT_LINE_START_X = 580 
RIGHT_LINE_START_Y = 430

INNER_LEFT_CIRCLE_X = 350
INNER_LEFT_CIRCLE_Y = 430
INNER_CIRCLE_RADIUS = 50

INNER_RIGHT_CIRCLE_X = 450
INNER_RIGHT_CIRCLE_Y = 430

CENTER_LINE_TOP_X = 400
CENTER_LINE_TOP_Y = 430
CENTER_LINE_BOTTOM_X = 400
CENTER_LINE_BOTTOM_Y = 150

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(1.0, 1.0, 1.0)  
    glPointSize(2.0)
    
    glBegin(GL_POINTS)
    points = MidpointCircle(CIRCLE_RADIUS, LEFT_CIRCLE_X, LEFT_CIRCLE_Y)
    for point in points:
        if point[1] >= LEFT_CIRCLE_Y:
            glVertex2f(point[0], point[1])

    points = MidpointCircle(CIRCLE_RADIUS, RIGHT_CIRCLE_X, RIGHT_CIRCLE_Y)
    for point in points:
        if point[1] >= RIGHT_CIRCLE_Y:
            glVertex2f(point[0], point[1])
    
    points = midPoint(LEFT_LINE_START_X, LEFT_LINE_START_Y, HEART_BOTTOM_X, HEART_BOTTOM_Y)
    for point in points:
        glVertex2f(point[0], point[1])
    
    points = midPoint(RIGHT_LINE_START_X, RIGHT_LINE_START_Y, HEART_BOTTOM_X, HEART_BOTTOM_Y)
    for point in points:
        glVertex2f(point[0], point[1])
    
    points = midPoint(CENTER_LINE_TOP_X, CENTER_LINE_TOP_Y, CENTER_LINE_BOTTOM_X, CENTER_LINE_BOTTOM_Y)
    for point in points:
        glVertex2f(point[0], point[1])
    
    points = MidpointCircle(INNER_CIRCLE_RADIUS, INNER_LEFT_CIRCLE_X, INNER_LEFT_CIRCLE_Y)
    for point in points:
        if point[1] >= INNER_LEFT_CIRCLE_Y:
            glVertex2f(point[0], point[1])
    
    points = MidpointCircle(INNER_CIRCLE_RADIUS, INNER_RIGHT_CIRCLE_X, INNER_RIGHT_CIRCLE_Y)
    for point in points:
        if point[1] >= INNER_RIGHT_CIRCLE_Y:
            glVertex2f(point[0], point[1])
    
    INNER_LEFT_LINE_START_X = INNER_LEFT_CIRCLE_X - INNER_CIRCLE_RADIUS
    INNER_LEFT_LINE_START_Y = INNER_LEFT_CIRCLE_Y
    points = midPoint(INNER_LEFT_LINE_START_X, INNER_LEFT_LINE_START_Y, HEART_BOTTOM_X, HEART_BOTTOM_Y)
    for point in points:
        glVertex2f(point[0], point[1])
    
    INNER_RIGHT_LINE_START_X = INNER_RIGHT_CIRCLE_X + INNER_CIRCLE_RADIUS
    INNER_RIGHT_LINE_START_Y = INNER_RIGHT_CIRCLE_Y
    points = midPoint(INNER_RIGHT_LINE_START_X, INNER_RIGHT_LINE_START_Y, HEART_BOTTOM_X, HEART_BOTTOM_Y)
    for point in points:
        glVertex2f(point[0], point[1])
    
    glEnd()
    glutSwapBuffers()

def MidpointCircle(radius, x0, y0):
    x = 0
    y = radius
    d = 1 - radius
    points = []
    
    points.extend(Circlepoints(x, y, x0, y0))
    
    while x <= y:
        if d < 0:
            d = d + 2 * x + 3
            x = x + 1
        else:
            d = d + (2 * x) - (2 * y) + 5
            x = x + 1
            y = y - 1
        
        points.extend(Circlepoints(x, y, x0, y0))
    
    return points


def Circlepoints(x, y, x0, y0):
    return [
        (x + x0, y + y0),
        (y + x0, x + y0),
        (y + x0, -x + y0),
        (x + x0, -y + y0),
        (-x + x0, -y + y0),
        (-y + x0, -x + y0),
        (-y + x0, x + y0),
        (-x + x0, y + y0)
    ]

def get_zone(x0, y0, x1, y1):
    dx = x1 - x0
    dy = y1 - y0

    if abs(dx) >= abs(dy):
        if dx >= 0 and dy >= 0:
            return 0
        elif dx >= 0 and dy < 0:
            return 7
        elif dx < 0 and dy >= 0:
            return 3
        else:
            return 4
    else:
        if dx >= 0 and dy >= 0:
            return 1
        elif dx >= 0 and dy < 0:
            return 6
        elif dx < 0 and dy >= 0:
            return 2
        else:
            return 5
        
def convert_to_zone_0(x, y, zone): 
    if zone == 0:
        return x, y
    elif zone == 1:
        return y, x
    elif zone == 2:
        return y, -x
    elif zone == 3:
        return -x, y
    elif zone == 4:
        return -x, -y
    elif zone == 5:
        return -y, -x
    elif zone == 6:
        return -y, x
    elif zone == 7:
        return x, -y
    
def convert_from_zone_0(x, y, zone):
    if zone == 0:
        return x, y
    elif zone == 1:
        return y, x
    elif zone == 2:
        return -y, x
    elif zone == 3:
        return -x, y
    elif zone == 4:
        return -x, -y
    elif zone == 5:
        return -y, -x
    elif zone == 6:
        return y, -x
    elif zone == 7:
        return x, -y

def midPoint(X1, Y1, X2, Y2):
    zone = get_zone(X1, Y1, X2, Y2)
    X1, Y1 = convert_to_zone_0(X1, Y1, zone)
    X2, Y2 = convert_to_zone_0(X2, Y2, zone)

    dx = X2 - X1
    dy = Y2 - Y1
    points = []

    d = dy - (dx / 2)
    x = X1
    y = Y1

    tpl = convert_from_zone_0(x, y, zone)
    points.append(tpl)

    while x < X2:
        x = x + 1
        if d < 0:
            d = d + dy
        else:
            d = d + (dy - dx)
            y = y + 1
        tpl = convert_from_zone_0(x, y, zone)
        points.append(tpl)

    return points

def reshape(width, height):
    glViewport(0, 0, width, height)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, width, 0, height)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

def init_glut_window():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA)
    glutInitWindowSize(WINDOW_WIDTH, WINDOW_HEIGHT)
    glutInitWindowPosition(400, 100)
    glutCreateWindow(b"Heart Shape - Midpoint Algorithm")
    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glClearColor(0.0, 0.0, 0.0, 1.0) 


def main():
    init_glut_window()
    glutMainLoop()


if __name__ == "__main__":
    main()
