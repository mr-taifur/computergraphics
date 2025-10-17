from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

Window_Width = 800
Window_Height = 600


X0,Y0 = 500,100
X1,Y1 = 100,500

def get_zone(x0,y0,x1,y1):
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
        
def convert_to_zone_0(x,y,zone):
    if zone == 0:
        return x,y
    elif zone == 1:
        return y,x
    elif zone == 2:
        return y,-x
    elif zone == 3:
        return -x,y
    elif zone == 4:
        return -x,-y
    elif zone == 5:
        return -y,-x
    elif zone == 6:
        return -y,x
    elif zone == 7:
        return x,-y
    

def convert_back_from_zone_0(points,zone):
    x, y = points
    if zone == 0:
        return x,y
    elif zone == 1:
        return y,x
    elif zone == 2:
        return -y,x
    elif zone == 3:
        return -x,y
    elif zone == 4:
        return -x,-y
    elif zone == 5:
        return -y,-x
    elif zone == 6:
        return y,-x
    elif zone == 7:
        return x,-y

# Midpoint Line Drawing Algorithm 

def midpoint_line(x0,y0,x1,y1):
    points = []
    zone = get_zone(x0,y0,x1,y1) 

#convert start and end points to zone 0
    x0_zone0, y0_zone0 = convert_to_zone_0(x0,y0,zone)
    x1_zone0, y1_zone0 = convert_to_zone_0(x1,y1,zone) 

    dx = x1_zone0 - x0_zone0
    dy = y1_zone0 - y0_zone0

    d = 2*dy - dx
    incE = 2*dy
    incNE = 2*(dy - dx)

    x = x0_zone0
    y = y0_zone0


    while x <= x1_zone0:
        #convert the point back to original zone
        real_x, real_y = convert_back_from_zone_0((x,y),zone)
        points.append((real_x, real_y))
        glVertex2f(real_x, real_y)
        if d < 0:
            d += incE
            x += 1
        else:
            d += incNE
            x += 1
            y += 1


def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glPointSize(2.0)
    glColor3f(0.0, 0.5, 1.0)

    glBegin(GL_POINTS)
    midpoint_line(X0,Y0,X1,Y1)
    glEnd()

    glPointSize(6.0)
    glColor3f(1.0, 1.0, 0.0)
    glBegin(GL_POINTS)
    glVertex2f(X0,Y0)
    glVertex2f(X1,Y1)
    glEnd()

    glFlush()
    glutSwapBuffers()

def init():
    glClearColor(0.0, 0.0, 0.0, 1.0)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, Window_Width, 0, Window_Height)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    glViewport(0, 0, Window_Width, Window_Height)
    glPointSize(2.0)
    glColor3f(1.0, 1.0, 1.0)
    glEnable(GL_POINT_SMOOTH)
    glHint(GL_POINT_SMOOTH_HINT, GL_NICEST)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    glEnable(GL_LINE_SMOOTH)
    glHint(GL_LINE_SMOOTH_HINT, GL_NICEST)

def init_glut_window():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(Window_Width, Window_Height)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Midpoint Line Drawing Algorithm")
    init()
    glutDisplayFunc(display)
    glutMainLoop()

def main():
    init_glut_window()
if __name__ == "__main__":
    main()
    