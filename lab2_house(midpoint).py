from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import math

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

points = []  

# House vertices
A = (100, 100)  
B = (300, 100)  
C = (300, 300)  
D = (100, 300)  
E = (100, 300) 
F = (300, 300) 
G = (200, 400)  
H = (200, 400)  
# Window vertices 
W1 = (150, 100)  
W2 = (250, 100)
W3 = (250, 200)  
W4 = (150, 200)  


def midpoint_line(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    x, y = x1, y1

    sx = 1 if x2 > x1 else -1
    sy = 1 if y2 > y1 else -1

    glBegin(GL_POINTS)
    glVertex2f(x, y)
    points.append((x, y))

    if dx > dy:
        d = 2 * dy - dx
        for i in range(dx):
            x += sx
            if d < 0:
                d += 2 * dy
            else:
                y += sy
                d += 2 * (dy - dx)
            glVertex2f(x, y)
            points.append((x, y))
    else:
        d = 2 * dx - dy
        for i in range(dy):
            y += sy
            if d < 0:
                d += 2 * dx
            else:
                x += sx
                d += 2 * (dx - dy)
            glVertex2f(x, y)
            points.append((x, y))
    glEnd()


def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glPointSize(2.0)
    glColor3f(0.0, 0.5, 1.0)

   
    edges = [
        (A, B), (B, C), (C, D), (D, A),
        (E, G), (F, G)
    ]

   
    window_edges = [
        (W1, W2), (W2, W3), (W3, W4), (W4, W1)
    ]

  
    for edge in edges + window_edges:
        midpoint_line(edge[0][0], edge[0][1], edge[1][0], edge[1][1])

 
    glPointSize(6.0)
    glColor3f(1.0, 1.0, 0.0)
    glBegin(GL_POINTS)
    for vertex in [A, B, C, D, E, F, G, H, W1, W2, W3, W4]:
        glVertex2i(int(vertex[0]), int(vertex[1]))
    glEnd()

    glutSwapBuffers()

    
    print("Midpoint Generated Points:")
    for p in points:
        print(p)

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
    glutCreateWindow(b"Midpoint Line Algorithm - House Drawing with Window")
    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glClearColor(0.0, 0.0, 0.0, 1.0)


def main():
    init_glut_window()
    glutMainLoop()

if __name__ == "__main__":
    main()
