# ui.py
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
from actions import state

def draw_text(x, y, text, size=GLUT_BITMAP_HELVETICA_18):
    glColor3f(0.0, 0.0, 0.0)
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(size, ord(ch))

def draw_health_bar():
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, 800, 0, 600)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    glDisable(GL_LIGHTING)
    glDisable(GL_DEPTH_TEST)

    glColor3f(0.5, 0.5, 0.5)
    glBegin(GL_QUADS)
    glVertex2f(20, 570); glVertex2f(220, 570)
    glVertex2f(220, 590); glVertex2f(20, 590)
    glEnd()

    glColor3f(1.0, 0.0, 0.0)
    bar_width = max(0, min(state.health, 100)) * 2
    glBegin(GL_QUADS)
    glVertex2f(20, 570); glVertex2f(20 + bar_width, 570)
    glVertex2f(20 + bar_width, 590); glVertex2f(20, 590)
    glEnd()

    if state.health <= 0:
        draw_text(340, 300, "GAME OVER", GLUT_BITMAP_HELVETICA_18)

    glEnable(GL_LIGHTING)
    glEnable(GL_DEPTH_TEST)

    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)
    glPopMatrix()

def draw_instructions():
    if state.show_instructions:
        # Dibujar texto en coordenadas de pantalla (0..800, 0..600)
        s = GLUT_BITMAP_HELVETICA_18

        # Cambiar a proyección ortográfica para UI y resetear modelview
        glMatrixMode(GL_PROJECTION)
        glPushMatrix()
        glLoadIdentity()
        gluOrtho2D(0, 800, 0, 600)
        glMatrixMode(GL_MODELVIEW)
        glPushMatrix()
        glLoadIdentity()

        # Desactivar iluminación y depth test para que el texto siempre se vea
        glDisable(GL_LIGHTING)
        glDisable(GL_DEPTH_TEST)

        draw_text(20, 540, "Controles:", s)
        draw_text(20, 520, "  C: Cambiar el modo de cámara", s)
        draw_text(20, 500, "  W/A/S/D: Moverte en primera persona", s)
        draw_text(20, 480, "  I/J/K/L: Mover objetos", s)
        draw_text(20, 460, "  1/2/3/4/5/6/0: Cambio de escenario y expresiones", s)
        draw_text(20, 440, "  H: Mostrar/ocultar instrucciones", s)
        draw_text(20, 420, "  R: Reiniciar valores", s)
        draw_text(20, 400, "  Flechas: Mover la posición del personaje", s)
        draw_text(20, 380, "  Space/Z: Elevar/descender la cámara", s)
        draw_text(20, 360, "  P: Reproducir/Pausar música", s)
        draw_text(20, 340, "  +: Más información", s)
        draw_text(20, 320, "  ESC: Salir del programa", s)

        if state.show_more_info:
            draw_text(30,290, "Realizado por: Emmanuel Morales Orihuela\nGracias por probarlo!")

        # Restaurar estados GL
        glEnable(GL_LIGHTING)
        glEnable(GL_DEPTH_TEST)

        glMatrixMode(GL_PROJECTION)
        glPopMatrix()
        glMatrixMode(GL_MODELVIEW)
        glPopMatrix()


def draw_mode_info():
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, 800, 0, 600)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    glDisable(GL_LIGHTING)
    glDisable(GL_DEPTH_TEST)

    color_text = "Color: Homogéneo" if state.color_mode == 0 else "Color: Degradado"
    material_text = "Textura: Activada" if state.use_material else "Textura: Desactivada"
    shading_names = ["Interpolado", "Gouraud", "Phong"]
    shading_text = f"Sombreado: {shading_names[state.shading_mode]}"

    draw_text(600, 570, color_text)
    draw_text(600, 550, material_text)
    draw_text(600, 530, shading_text)

    glEnable(GL_LIGHTING)
    glEnable(GL_DEPTH_TEST)

    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)
    glPopMatrix()
