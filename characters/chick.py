from utils.coords import *
from characters import objects
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import math
from actions.camera import cam_pos
from actions import state, colors as c
from characters import objects as obj
import numpy as np


def trasladar_punto(punto, dx=0, dy=0, dz=0):
    """
    Traslada un punto en el espacio 3D según los factores especificados.
    
    Args:
        punto: tuple o list (x, y, z) - Coordenada a trasladar
        dx: float - Factor de traslación en el eje X (default: 0)
        dy: float - Factor de traslación en el eje Y (default: 0)
        dz: float - Factor de traslación en el eje Z (default: 0)
    
    Returns:
        tuple: Nueva coordenada trasladada (x+dx, y+dy, z+dz)
    
    Ejemplos:
        >>> trasladar_punto((1, 2, 3), dx=5)
        (6, 2, 3)
        
        >>> trasladar_punto((0, 0, 0), dx=1, dy=2, dz=3)
        (1, 2, 3)
        
        >>> trasladar_punto([5, 10, -2], dy=-3)
        (5, 7, -2)
    """
    return (punto[0] + dx, punto[1] + dy, punto[2] + dz)


def trasladar_puntos(puntos, dx=0, dy=0, dz=0):
    """
    Traslada múltiples puntos en el espacio 3D según los factores especificados.
    
    Args:
        puntos: list/tuple de puntos (x, y, z) - Lista de coordenadas a trasladar
        dx: float - Factor de traslación en el eje X (default: 0)
        dy: float - Factor de traslación en el eje Y (default: 0)
        dz: float - Factor de traslación en el eje Z (default: 0)
    
    Returns:
        tuple: Tupla con todos los puntos trasladados
    
    Ejemplos:
        >>> base = ((0,0,0), (1,0,0), (1,0,1), (0,0,1))
        >>> trasladar_puntos(base, dy=2)
        ((0, 2, 0), (1, 2, 0), (1, 2, 1), (0, 2, 1))
    """
    return tuple(trasladar_punto(p, dx, dy, dz) for p in puntos)


def draw_face():
    glPushMatrix()
    obj.draw_sphere(B,1.05,c.YELLOW_FLOAT_RGB)

    # Globos oculares
    obj.draw_sphere(N1,0.2,c.WHITE_FLOAT_RGB)
    obj.draw_sphere(M1,0.2,c.WHITE_FLOAT_RGB)

    # Pico
    obj.draw_cone(I,J,0.3,c.ORANGE_FLOAT_RGB,False)
    glColor3f(0,0,0)
    obj.draw_line(L,J,2)
    obj.draw_line(K,J,2)

    glPopMatrix()

def draw_expressions():
    match state.expression:
        case "angry":
            # Ojos rojos
            obj.draw_sphere(P1,0.1,c.RED_FLOAT_RGB)
            obj.draw_sphere(O1,0.1,c.RED_FLOAT_RGB)

            # Cejas
            obj.draw_line(W1,V1)
            obj.draw_line(Q1,U1)

        case "preoccupied":
            obj.draw_sphere(P1,0.1,(0,0,0))
            obj.draw_sphere(O1,0.1,(0,0,0))  

            # Cejas
            obj.draw_line(Z1,A2)
            obj.draw_line(C2,B2) 
        case "crazy":
            obj.draw_sphere(T1,0.1,(0,0,0))
            obj.draw_sphere(D2,0.1,(0,0,0))  

            # Cejas
            obj.draw_line(W1,V1)
            obj.draw_line(Q1,U1)
        
        case "sad":
            # OJOS
            obj.draw_sphere(E2,0.1,(0,0,0))
            obj.draw_sphere(F2,0.1,(0,0,0))          
            # CEJAS
            obj.draw_line(Z1,A2)
            obj.draw_line(C2,B2) 
        case "admiring":
            # OJOS
            obj.draw_sphere(P1,0.125,(0,0,0))
            obj.draw_sphere(O1,0.125,(0,0,0))

            # CEJAS
            obj.draw_line(Z1,trasladar_punto(A2,dy=-0.1))
            obj.draw_line(C2,trasladar_punto(B2,dy=-0.1)) 
        case "blushing":
            obj.draw_sphere(G2,0.1,(0,0,0))
            obj.draw_sphere(T1,0.1,(0,0,0))

            glColor3f(*c.PINK_FLOAT_RGB)
            fact = 0.2
            obj.draw_circle_3D(R1,[R1[0],R1[1]+fact,R1[2]])
            obj.draw_circle_3D(S1,[S1[0],S1[1]+fact,S1[2]])
        case _:
            obj.draw_sphere(P1,0.1,(0,0,0))
            obj.draw_sphere(O1,0.1,(0,0,0))


def draw_feets():
    s = state.expression
    if s == "angry":
        # Pierna izq
        G_ = trasladar_punto(G,0,1,2)
        obj.dibujar_cilindro(F,G_,0.1,color=c.ORANGE_FLOAT_RGB)
        obj.draw_sphere(F,0.15,c.ORANGE_FLOAT_RGB)
        obj.draw_sphere(G_,0.15,c.ORANGE_FLOAT_RGB)

        # Pierna der
        obj.draw_sphere(E,0.15,c.ORANGE_FLOAT_RGB)
        obj.dibujar_cilindro(E,H,0.1,color=c.ORANGE_FLOAT_RGB)
        obj.draw_sphere(H,0.15,c.ORANGE_FLOAT_RGB)
    elif s == "crazy":
        # Pierna izq
        obj.dibujar_cilindro(F,G,0.1,color=c.ORANGE_FLOAT_RGB)
        obj.draw_sphere(F,0.15,c.ORANGE_FLOAT_RGB)
        obj.draw_sphere(G,0.15,c.ORANGE_FLOAT_RGB)

        # Pierna der
        H_ = trasladar_punto(H,0,1,2)
        obj.draw_sphere(E,0.15,c.ORANGE_FLOAT_RGB)
        obj.dibujar_cilindro(E,H_,0.1,color=c.ORANGE_FLOAT_RGB)
        obj.draw_sphere(H_,0.15,c.ORANGE_FLOAT_RGB)
    elif s == "dead":
        glPushMatrix()
        glTranslatef(0,-1.0,0.2)        # Pierna izq
        obj.dibujar_cilindro(F,G,0.1,color=c.ORANGE_FLOAT_RGB)
        obj.draw_sphere(F,0.15,c.ORANGE_FLOAT_RGB)
        obj.draw_sphere(G,0.15,c.ORANGE_FLOAT_RGB)

        # Pierna der
        obj.draw_sphere(E,0.15,c.ORANGE_FLOAT_RGB)
        obj.dibujar_cilindro(E,H,0.1,color=c.ORANGE_FLOAT_RGB)
        obj.draw_sphere(H,0.15,c.ORANGE_FLOAT_RGB)

        glPopMatrix()
        obj.dibujar_cilindro(H,I2,0.1,color=c.ORANGE_FLOAT_RGB)
        obj.draw_sphere(I2,0.15,c.ORANGE_FLOAT_RGB)

        obj.dibujar_cilindro(G,H2,0.1,color=c.ORANGE_FLOAT_RGB)
        obj.draw_sphere(H2,0.15,c.ORANGE_FLOAT_RGB)


    else:
        # Pierna izq
        obj.dibujar_cilindro(F,G,0.1,color=c.ORANGE_FLOAT_RGB)
        obj.draw_sphere(F,0.15,c.ORANGE_FLOAT_RGB)
        obj.draw_sphere(G,0.15,c.ORANGE_FLOAT_RGB)

        # Pierna der
        obj.draw_sphere(E,0.15,c.ORANGE_FLOAT_RGB)
        obj.dibujar_cilindro(E,H,0.1,color=c.ORANGE_FLOAT_RGB)
        obj.draw_sphere(H,0.15,c.ORANGE_FLOAT_RGB)

def draw_wings():
    s = state.expression
    
    if s == "preoccupied" or s == "sad":
       fact = -0.75
       set1 = trasladar_puntos((A1,G1,H1,I1),dy=fact) 
       set2 = trasladar_puntos((F1,J1,K1,L1), dy=fact)

       # Ala izq
       obj.draw_prism((V,U,W,Z),set1,color=c.YELLOW_FLOAT_RGB)

       # Ala der
       obj.draw_prism(set2,(E1,C1,B1,D1),color=c.YELLOW_FLOAT_RGB)
    else:
        # Ala izq
        obj.draw_prism((V,U,W,Z),(A1,G1,H1,I1),color=c.YELLOW_FLOAT_RGB)

        # Ala der
        obj.draw_prism((F1,J1,K1,L1),(E1,C1,B1,D1),color=c.YELLOW_FLOAT_RGB)
            
def draw_chick():
    glPushMatrix()
    glPushMatrix()
    glTranslatef(0,-1.0,0.2)
    # Cuello
    obj.dibujar_cilindro(C,D,0.2,color=c.YELLOW_FLOAT_RGB)
    obj.draw_sphere(C,0.2,c.YELLOW_FLOAT_RGB)
    obj.draw_sphere(D,0.2,c.YELLOW_FLOAT_RGB)

    # Cuerpo
    obj.draw_sphere(A,1.4,c.YELLOW_FLOAT_RGB)
    # Cola
    obj.draw_prism((Q,S,T,R),(M,N,O,P),color=c.YELLOW_FLOAT_RGB)

    draw_face()
    draw_expressions()
    draw_wings()
    glPopMatrix()
    draw_feets()

    # obj.draw_plane()
    glPopMatrix()

