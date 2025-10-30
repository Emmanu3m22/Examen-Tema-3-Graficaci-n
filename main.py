# main.py
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import importlib
from OpenGL.GLUT import glutInit

from actions import state, camera, update, scene, ui, audio
from characters import chick, collision_objects as coll_obj
from utils import initialize, input_handlers


def draw_light_source():
    glDisable(GL_LIGHTING)
    glPushMatrix()
    glTranslatef(state.light_pos[0], state.light_pos[1], state.light_pos[2])
    glColor3f(0.0, 0.0, 0.0)
    glutSolidSphere(2, 16, 16)
    glPopMatrix()
    glEnable(GL_LIGHTING)

def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    # actualizar luz
    glLightfv(GL_LIGHT0, GL_POSITION, state.light_pos)
    glLightfv(GL_LIGHT0, GL_DIFFUSE, state.light_color)
    glLightfv(GL_LIGHT0, GL_SPECULAR, state.light_color)

    draw_light_source()

    # aplicar cámara
    camera.apply_camera()

    #dibuja escenario
    scene.draw_room()

    # dibujar zorro y objetos
    glPushMatrix()
    #glTranslatef(0, 0, 0)
    
    glTranslatef(state.chick_x, 0, state.chick_z)
    glRotatef(state.rotate_y, 0, 1, 0)  # Rotación horizontal (Y)
    glRotatef(state.rotate_x, 1, 0, 0)  # Rotación vertical (X)



    # Aplicar rotación del zorro desde las variables del estado

    chick.draw_chick()
    glPopMatrix()

    coll_obj.draw_objects()

    # ui.draw_health_bar()
    ui.draw_instructions()

    glutSwapBuffers()

def reshape(w, h):
    if h == 0: h = 1
    glViewport(0, 0, w, h)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45, w / h, 0.1, 100.0)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()  # Aseguramos que la matriz modelview esté limpia

def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA | GLUT_DEPTH)
    glutInitWindowSize(800, 600)
    glutCreateWindow(b"Pollito 3D - Graficacion")

    importlib.reload(initialize)
    initialize.init_scene_textures()
    initialize.init_iluminacion()
    audio.init_audio()
    

    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glutKeyboardFunc(input_handlers.keyboard)
    glutSpecialFunc(input_handlers.special_keys)
    glutMouseFunc(input_handlers.mouse)
    glutMotionFunc(input_handlers.motion)
    glutPassiveMotionFunc(input_handlers.passive_motion)
    glutTimerFunc(16, update.update, 0)
    glutMainLoop()

if __name__ == "__main__":
    main()