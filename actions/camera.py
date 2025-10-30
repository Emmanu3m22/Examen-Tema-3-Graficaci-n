from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import math
from actions import state  # variables globales como cam_pos, yaw, pitch

# Posición y orientación de cámara
cam_pos = [0.0, 5.0, 8.0]  # x, y, z
cam_rot = [-1.0,5.0]
yaw = 0.0   # rotación horizontal
pitch = 0.0 # rotación vertical

# Velocidades
cam_speed = 0.2
rotation_speed = 2.0
zoom_speed = 0.3

# Mouse tracking
mouse_down = False
last_mouse_x, last_mouse_y = 0, 0
mouse_sensitivity = 0.1


def apply_camera():
    if state.camera_mode == 0:
        
        eye_x = state.chick_x
        eye_y = 6.3
        eye_z = state.chick_z + 8.0  # detrás del zorro

        center_x = state.chick_x
        center_y = 5.0
        center_z = state.chick_z

        gluLookAt(eye_x, eye_y, eye_z,
                  center_x, center_y, center_z,
                  0.0, 1.0, 0.0)  # Cambiado el vector UP para apuntar en Y
    elif state.camera_mode == 1:
        # Cámara estática tradicional con zoom
        glTranslatef(0.0, -5.0, -state.zoom)
    elif state.camera_mode == 2:
        # print("camera mode == 2")
        glLoadIdentity()
        glRotatef(cam_rot[0],1,0,0) ###
        glRotatef(cam_rot[1],0,1,0) ###
        glTranslatef(-cam_pos[0],-cam_pos[1],-cam_pos[2])

        

def calc_keys_movement_camera(movement):
    if movement == "W": 
        cam_pos[2] -= cam_speed * math.cos(math.radians(cam_rot[1]))
        cam_pos[0] += cam_speed * math.sin(math.radians(cam_rot[1]))
    if movement == "A":
        cam_pos[0] -= cam_speed * math.cos(math.radians(cam_rot[1]))
        cam_pos[2] -= cam_speed * math.sin(math.radians(cam_rot[1]))
    if movement == "S":
        cam_pos[2] += cam_speed * math.cos(math.radians(cam_rot[1]))
        cam_pos[0] -= cam_speed * math.sin(math.radians(cam_rot[1]))
    if movement == "D":
        cam_pos[0] += cam_speed * math.cos(math.radians(cam_rot[1]))
        cam_pos[2] += cam_speed * math.sin(math.radians(cam_rot[1]))
    if movement == " ":
        cam_pos[1] += cam_speed
    if movement == "SHIFT":
        cam_pos[1] -= cam_speed

def calc_mouse_camera_rotation(x,y):
    x -= glutGet(GLUT_WINDOW_WIDTH) / 2
    y -= glutGet(GLUT_WINDOW_HEIGHT) / 2
    x = int(x)
    y = int(y)
    # print(f"x = {x}, y = {y}")
    cam_rot[0] += y * mouse_sensitivity
    cam_rot[1] += x * mouse_sensitivity

    # Limitar la rotación vertical
    cam_rot[0] = max(-90, min(90, cam_rot[0]))


# Manejo de flechas y teclas especiales
def handle_special_keys(key, x, y):
    global cam_pos, yaw, pitch

    # Movimiento relativo a la orientación
    forward = [
        math.sin(math.radians(yaw)),
        0,
        -math.cos(math.radians(yaw))
    ]
    right = [
        math.cos(math.radians(yaw)),
        0,
        math.sin(math.radians(yaw))
    ]

    if key == GLUT_KEY_UP:      # ↑ avanzar
        cam_pos[0] += forward[0] * cam_speed
        cam_pos[2] += forward[2] * cam_speed
    elif key == GLUT_KEY_DOWN:  # ↓ retroceder
        cam_pos[0] -= forward[0] * cam_speed
        cam_pos[2] -= forward[2] * cam_speed
    elif key == GLUT_KEY_LEFT:  # ← mover izquierda
        cam_pos[0] -= right[0] * cam_speed
        cam_pos[2] -= right[2] * cam_speed
    elif key == GLUT_KEY_RIGHT: # → mover derecha
        cam_pos[0] += right[0] * cam_speed
        cam_pos[2] += right[2] * cam_speed
    elif key == GLUT_KEY_PAGE_UP:  # subir
        cam_pos[1] += zoom_speed
    elif key == GLUT_KEY_PAGE_DOWN:  # bajar
        cam_pos[1] -= zoom_speed

    glutPostRedisplay()

# Manejo del mouse
def mouse(button, state, x, y):
    global mouse_down, last_mouse_x, last_mouse_y
    if button == GLUT_LEFT_BUTTON:
        mouse_down = (state == GLUT_DOWN)
        last_mouse_x, last_mouse_y = x, y

def motion(x, y):
    global yaw, pitch, last_mouse_x, last_mouse_y
    
        
    if not mouse_down:
        return
    dx = x - last_mouse_x
    dy = y - last_mouse_y

    yaw += dx * 0.2      # sensibilidad horizontal
    pitch += dy * 0.2    # sensibilidad vertical
    pitch = max(-89, min(89, pitch))  # limitar rotación vertical

    last_mouse_x = x
    last_mouse_y = y
    glutPostRedisplay()


    
