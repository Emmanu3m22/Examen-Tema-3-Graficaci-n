# light_control.py
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import glutPostRedisplay
from actions import state


def handle_light_keys(key):
    """Permite mover y cambiar el color de la luz con teclas específicas."""
    moved = False

    # Foco de luz
    if key == b'g':  # Subir
        state.light_pos[1] += 1.0
        state.light_color[:] = [1.0, 0.0, 0.0, 1.0]  # Rojo
        moved = True
    elif key == b'f':  # Bajar
        state.light_pos[1] -= 1.0
        state.light_color[:] = [0.0, 1.0, 0.0, 1.0]  # Verde
        moved = True
    elif key == b'v':  # Izquierda
        state.light_pos[0] -= 1.0
        state.light_color[:] = [0.0, 0.0, 1.0, 1.0]  # Azul
        moved = True
    elif key == b'b':  # Derecha
        state.light_pos[0] += 1.0
        state.light_color[:] = [1.0, 0.0, 1.0, 1.0]  # Magenta
        moved = True
    elif key == b'd':  # Fondo
        state.light_pos[2] += 1.0
        state.light_color[:] = [1.0, 1.0, 0.0, 1.0]  # Amarillo
        moved = True
    elif key == b'c':  # Frente
        state.light_pos[2] -= 1.0
        state.light_color[:] = [0.0, 1.0, 1.0, 1.0]  # Cian
        moved = True

    if moved:
        print(f"Luz movida a: {state.light_pos}, color: {state.light_color}")
        # Actualizar luz en OpenGL
        glLightfv(GL_LIGHT0, GL_POSITION, state.light_pos)
        glLightfv(GL_LIGHT0, GL_DIFFUSE, state.light_color)
        glLightfv(GL_LIGHT0, GL_SPECULAR, state.light_color)
        glutPostRedisplay()
