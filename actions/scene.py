from OpenGL.GL import *
from actions import state
import math

def draw_wall(texture_id, x1, y1, z1, x2, y2, z2):

    # print(f"texture_id: {texture_id}")
    
    # Calcular las normales
    if y1 == y2:  # Techo o piso
        if y1 < 0:  # Piso
            glNormal3f(0.0, 1.0, 0.0)  # Normal hacia arriba
        else:  # Ceiling
            glNormal3f(0.0, -1.0, 0.0)  # Normal hacia abajo
    else:
        # Cálculos de la normal para los walls
        p1 = (x1, y1, z1)
        p2 = (x2, y1, z2)
        p3 = (x2, y2, z2)
        ux, uy, uz = (p2[i] - p1[i] for i in range(3))
        vx, vy, vz = (p3[i] - p1[i] for i in range(3))
        nx = uy * vz - uz * vy
        ny = uz * vx - ux * vz
        nz = ux * vy - uy * vx
        length = math.sqrt(nx*nx + ny*ny + nz*nz)
        if length != 0:
            nx /= length; ny /= length; nz /= length
            glNormal3f(nx, ny, nz)

    # Asegurar que usamos color blanco para que las texturas sean visibles
    glColor3f(1.0, 1.0, 1.0)
    
    if texture_id:
        glEnable(GL_TEXTURE_2D)
        glBindTexture(GL_TEXTURE_2D, texture_id)
    
    glBegin(GL_QUADS)
    # Para el techo o el piso se ajustan las coordenadas de las texturas y el orden de los vértices
    if y1 == y2:  # Piso o techo
        glTexCoord2f(0.0, 0.0); glVertex3f(x1, y1, z1)
        glTexCoord2f(1.0, 0.0); glVertex3f(x2, y1, z1)
        glTexCoord2f(1.0, 1.0); glVertex3f(x2, y1, z2)
        glTexCoord2f(0.0, 1.0); glVertex3f(x1, y1, z2)
    else:  # Walls
        glTexCoord2f(0.0, 0.0); glVertex3f(x1, y1, z1)
        glTexCoord2f(1.0, 0.0); glVertex3f(x2, y1, z2)
        glTexCoord2f(1.0, 1.0); glVertex3f(x2, y2, z2)
        glTexCoord2f(0.0, 1.0); glVertex3f(x1, y2, z1)
    glEnd()
    
    if texture_id:
        glBindTexture(GL_TEXTURE_2D, 0)

def draw_room():
    glEnable(GL_TEXTURE_2D)

    bounds = state.scene_bounds
    x_min, x_max = bounds["x"]
    y_min, y_max = bounds["y"]
    z_min, z_max = bounds["z"]
    scene = state.scenes[state.scenes_dict[state.expression]]
    draw_wall(scene["floor"],   x_min, y_min, z_min, x_max, y_min, z_max)
    draw_wall(scene["ceiling"], x_min, y_max, z_min, x_max, y_max, z_max)
    draw_wall(scene["front"],   x_min, y_min, z_max, x_max, y_max, z_max)
    draw_wall(scene["back"],    x_max, y_min, z_min, x_min, y_max, z_min)
    draw_wall(scene["left"],    x_min, y_min, z_min, x_min, y_max, z_max)
    draw_wall(scene["right"],   x_max, y_min, z_max, x_max, y_max, z_min)

    glDisable(GL_TEXTURE_2D)
