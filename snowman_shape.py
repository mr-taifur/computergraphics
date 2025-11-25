from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

# Window size constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

# Snowman - three circles of decreasing size, stacked vertically
# Bottom circle (largest - body)
BOTTOM_CIRCLE_X = 400
BOTTOM_CIRCLE_Y = 180
BOTTOM_CIRCLE_RADIUS = 120

# Middle circle (medium - torso)
MIDDLE_CIRCLE_X = 400
MIDDLE_CIRCLE_Y = 300
MIDDLE_CIRCLE_RADIUS = 90

# Top circle (smallest - head)
TOP_CIRCLE_X = 400
TOP_CIRCLE_Y = 470
TOP_CIRCLE_RADIUS = 80

# Eyes on the head (two small circles)
LEFT_EYE_X = 375
LEFT_EYE_Y = 520
EYE_RADIUS = 7

RIGHT_EYE_X = 425
RIGHT_EYE_Y = 520

# Nose (diagonal line)
NOSE_START_X = 400
NOSE_START_Y = 500
NOSE_END_X = 420
NOSE_END_Y = 490

# Mouth (lower half circle - smile)
MOUTH_CENTER_X = 400
MOUTH_CENTER_Y = 480
MOUTH_RADIUS = 25

# Buttons on middle circle (2 small circles vertically aligned)
BUTTON_TOP_X = 400
BUTTON_TOP_Y = 360
BUTTON_RADIUS = 6

BUTTON_BOTTOM_X = 400
BUTTON_BOTTOM_Y = 300


def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(1.0, 1.0, 1.0)  # White color
    glPointSize(2.0)
    
    glBegin(GL_POINTS)
    
    # Draw bottom circle (body)
    points = MidpointCircle(BOTTOM_CIRCLE_RADIUS, BOTTOM_CIRCLE_X, BOTTOM_CIRCLE_Y)
    for point in points:
        glVertex2f(point[0], point[1])
    
    # Draw middle circle (torso)
    points = MidpointCircle(MIDDLE_CIRCLE_RADIUS, MIDDLE_CIRCLE_X, MIDDLE_CIRCLE_Y)
    for point in points:
        glVertex2f(point[0], point[1])
    
    # Draw top circle (head)
    points = MidpointCircle(TOP_CIRCLE_RADIUS, TOP_CIRCLE_X, TOP_CIRCLE_Y)
    for point in points:
        glVertex2f(point[0], point[1])
    
    # Draw left eye
    points = MidpointCircle(EYE_RADIUS, LEFT_EYE_X, LEFT_EYE_Y)
    for point in points:
        glVertex2f(point[0], point[1])
    
    # Draw right eye
    points = MidpointCircle(EYE_RADIUS, RIGHT_EYE_X, RIGHT_EYE_Y)
    for point in points:
        glVertex2f(point[0], point[1])
    
    # Draw nose (diagonal line)
    points = midPoint(NOSE_START_X, NOSE_START_Y, NOSE_END_X, NOSE_END_Y)
    for point in points:
        glVertex2f(point[0], point[1])
    
    # Draw mouth (lower half circle for smile)
    points = MidpointCircle(MOUTH_RADIUS, MOUTH_CENTER_X, MOUTH_CENTER_Y)
    for point in points:
        # Only draw lower half (y <= center_y)
        if point[1] <= MOUTH_CENTER_Y:
            glVertex2f(point[0], point[1])
    
    # Draw buttons on middle circle
    points = MidpointCircle(BUTTON_RADIUS, BUTTON_TOP_X, BUTTON_TOP_Y)
    for point in points:
        glVertex2f(point[0], point[1])
    
    points = MidpointCircle(BUTTON_RADIUS, BUTTON_BOTTOM_X, BUTTON_BOTTOM_Y)
    for point in points:
        glVertex2f(point[0], point[1])
    
    glEnd()
    glutSwapBuffers()


# =================== Midpoint Circle Algorithm ===================
def MidpointCircle(radius, x0, y0):
    """
    Midpoint Circle Algorithm
    Draws a circle using 8-way symmetry
    """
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
    """
    Generate 8 symmetric points for circle
    """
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


# =================== Midpoint Line Drawing Algorithm ===================
def get_zone(x0, y0, x1, y1):
    """Determine which zone the line falls into (0-7)"""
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
    """Convert coordinates from any zone to zone 0"""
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
    """Convert coordinates from zone 0 back to original zone"""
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
    """
    Midpoint Line Drawing Algorithm
    Uses zone conversion for all 8 octants
    """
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


# =================== OpenGL Setup ===================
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
    glutCreateWindow(b"Snowman Shape - Midpoint Algorithm")
    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glClearColor(0.0, 0.0, 0.0, 1.0)  # Black background


def main():
    """
    Program entry point.
    Initialize GLUT and window, then enter main loop.
    """
    init_glut_window()
    glutMainLoop()


if __name__ == "__main__":
    main()
