from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

Window_Width = 800
Window_Height = 600

# Cube vertices
A = (300, 100)
B = (500, 100)
C = (500, 300)
D = (300, 300)
E = (350, 150)
F = (550, 150)
G = (550, 350)
H = (350, 350)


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
    if zone == 0: return x, y
    elif zone == 1: return y, x
    elif zone == 2: return y, -x
    elif zone == 3: return -x, y
    elif zone == 4: return -x, -y
    elif zone == 5: return -y, -x
    elif zone == 6: return -y, x
    elif zone == 7: return x, -y

def convert_back_from_zone_0(points, zone):
    x, y = points
    if zone == 0: return x, y
    elif zone == 1: return y, x
    elif zone == 2: return -y, x
    elif zone == 3: return -x, y
    elif zone == 4: return -x, -y
    elif zone == 5: return -y, -x
    elif zone == 6: return y, -x
    elif zone == 7: return x, -y


def midpoint_line(x0, y0, x1, y1):
    zone = get_zone(x0, y0, x1, y1)
    x0_z, y0_z = convert_to_zone_0(x0, y0, zone)
    x1_z, y1_z = convert_to_zone_0(x1, y1, zone)

    dx = x1_z - x0_z
    dy = y1_z - y0_z

    d = 2 * dy - dx
    incE = 2 * dy
    incNE = 2 * (dy - dx)

    x, y = x0_z, y0_z

    step = 1 if x1_z > x0_z else -1
    while (x <= x1_z and step > 0) or (x >= x1_z and step < 0):
        rx, ry = convert_back_from_zone_0((x, y), zone)
        glVertex2f(rx, ry)
        if d < 0:
            d += incE
            x += step
        else:
            d += incNE
            x += step
            y += 1 if dy > 0 else -1


def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(0.0, 0.7, 1.0)
    glPointSize(2.0)

    glBegin(GL_POINTS)
    edges = [
        (A, B), (B, C), (C, D), (D, A),
        (E, F), (F, G), (G, H), (H, E),
        (A, E), (B, F), (C, G), (D, H)
    ]
    for e in edges:
        midpoint_line(e[0][0], e[0][1], e[1][0], e[1][1])
    glEnd()


    glPointSize(6.0)
    glColor3f(1.0, 1.0, 0.0)
    glBegin(GL_POINTS)
    for v in [A, B, C, D, E, F, G, H]:
        glVertex2f(v[0], v[1])
    glEnd()

    glutSwapBuffers()


def init():
    glClearColor(0.0, 0.0, 0.0, 1.0)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, Window_Width, 0, Window_Height)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

def init_glut_window():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(Window_Width, Window_Height)
    glutInitWindowPosition(200, 100)
    glutCreateWindow(b"Midpoint Line with 8-Zone Cube (Right Direction)")
    init()
    glutDisplayFunc(display)
    glutMainLoop()

def main():
    init_glut_window()

if __name__ == "__main__":
    main()
