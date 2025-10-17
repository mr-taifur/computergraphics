from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import math

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

points = []  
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

def dda_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))

    if steps == 0:
        glBegin(GL_POINTS)
        glVertex2f(x1, y1)
        glEnd()
        points.append((round(x1), round(y1)))
        return

    x_increment = dx / steps
    y_increment = dy / steps
    x = x1
    y = y1

    glBegin(GL_POINTS)
    for i in range(int(steps) + 1):
        pixel_x = round(x)
        pixel_y = round(y)
        glVertex2f(pixel_x, pixel_y)
        points.append((pixel_x, pixel_y))
        x += x_increment
        y += y_increment
    glEnd()

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glPointSize(2.0)
    glColor3f(0.0, 0.5, 1.0)

    # Edges of the house
    edges = [
        (A, B), (B, C), (C, D), (D, A), 
        (E, G), (F, G)
    ]

    # Edges of the window
    window_edges = [
        (W1, W2), (W2, W3), (W3, W4), (W4, W1)
    ]

    # Draw all edges
    for edge in edges + window_edges:
        dda_line(edge[0][0], edge[0][1], edge[1][0], edge[1][1])

    # Draw vertices as points
    glPointSize(6.0)
    glColor3f(1.0, 1.0, 0.0)
    glBegin(GL_POINTS)
    for vertex in [A, B, C, D, E, F, G, H, W1, W2, W3, W4]:
        glVertex2i(int(vertex[0]), int(vertex[1]))
    glEnd()

    glutSwapBuffers()

    # Print all generated points
    print("DDA Generated Points:")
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
    glutCreateWindow(b"DDA House Drawing with Window - PyOpenGL + GLUT")
    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glClearColor(0.0, 0.0, 0.0, 1.0)

def main():
    init_glut_window()
    glutMainLoop()

if __name__ == "__main__":
    main()
