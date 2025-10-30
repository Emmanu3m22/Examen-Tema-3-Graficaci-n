from OpenGL.GL import *

lightning = False    
def format_RGB(r,g,b):
    return (r/255.0,g/255.0,b/255.0)

YELLOW_FLOAT_RGB = format_RGB(255,215,47)
YELLOW_DARKER_FLOAT_RGB = format_RGB(140,133,0)
ORANGE_FLOAT_RGB = format_RGB(255,164,46)
WHITE_FLOAT_RGB = format_RGB(255,255,255)
BLACK_FLOAT_RGB = format_RGB(0,0,0)
RED_FLOAT_RGB = format_RGB(255,0,0)
PINK_FLOAT_RGB = format_RGB(245,56,134)

def normColorRGBA(r,g,b,a):
    return [r/255,g/255,b/255,a/255]


def set_color(color=[0.0,0.0,0.0,0.1], brillo = 50.0):
    """color es un vector que contiene los valores RGBA de 0 a 255"""
    color = normColorRGBA(color[0],color[1],color[2],color[3])

    if lightning:
        # Material del cubo
        glMaterialfv(GL_FRONT, GL_AMBIENT, [color[0]*0.3, color[1]*0.3, color[2]*0.3, 1.0]) # ¿Por qué se multiplica todo por 0.3?
        glMaterialfv(GL_FRONT, GL_DIFFUSE, [color[0], color[1], color[2], 1.0])
        glMaterialfv(GL_FRONT, GL_SPECULAR, [0.5, 0.5, 0.5, 1.0])
        glMaterialf(GL_FRONT, GL_SHININESS, 1.0)
    else:
        glColor3f(color[0], color[1], color[2]) 
