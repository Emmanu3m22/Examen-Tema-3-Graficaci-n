# input_handlers.py
from OpenGL.GLUT import *
from actions import state
from actions import camera, audio
from utils import  light_control
import sys
from characters.collision_objects import change_objects


def mouse(button, state_btn, x, y):
    state.mouse_down = (state_btn == GLUT_DOWN and button == GLUT_LEFT_BUTTON)
    state.last_mouse_x, state.last_mouse_y = x, y

    # Scroll para zoom
    if button == 3:  # scroll up
        state.zoom = max(1.0, state.zoom - 1.0)  # Acercar
    elif button == 4:  # scroll down
        state.zoom = min(60.0, state.zoom + 1.0)  # Alejar


    # Pasar control a cámara
    camera.mouse(button, state_btn, x, y)

    glutPostRedisplay()

def passive_motion(x,y):
    if state.camera_mode == 2:
        camera.calc_mouse_camera_rotation(x,y)
        # glutGet devuelve enteros; dividir con '/' produce floats en Python
        # glutWarpPointer espera enteros (GLint), por eso hacemos división entera (//)
        center_x = glutGet(GLUT_WINDOW_WIDTH) // 2
        center_y = glutGet(GLUT_WINDOW_HEIGHT) // 2
        glutWarpPointer(int(center_x), int(center_y))

    glutPostRedisplay()

def motion(x, y):
    dx = x - state.last_mouse_x
    dy = y - state.last_mouse_y

    # Mover al zorro con el mouse (posicionalmente, no solo rotar)
    sensitivity = 0.01
    state.chick_x += dx * sensitivity
    state.chick_z += dy * sensitivity  # Invertido si quieres invertir eje

    # También actualizar la rotación del zorro si quieres mantenerlo
    state.rotate_y += dx * 0.3
    state.rotate_x += dy * 0.3

    state.last_mouse_x = x
    state.last_mouse_y = y

    camera.motion(x, y)
    glutPostRedisplay()




# Teclas especiales como flechas

def special_keys(key, x, y):
    # camera.handle_special_keys(key, x, y)
    # modifiers = glutGetModifiers()
    # is_shift_active = modifiers == GLUT_ACTIVE_SHIFT
    # print(f"modifiers = {modifiers}")

    # if is_shift_active and state.camera_mode == 2:
    #     camera.calc_keys_movement_camera("SHIFT")


    if key == GLUT_KEY_UP:
        state.chick_z -= state.chick_speed
    elif key == GLUT_KEY_DOWN:
        state.chick_z += state.chick_speed
    elif key == GLUT_KEY_LEFT:
        state.chick_x -= state.chick_speed
    elif key == GLUT_KEY_RIGHT:
        state.chick_x += state.chick_speed
    
    # Aún permite usar zoom con flechas si quieres combinar:
    # if key == GLUT_KEY_PAGE_UP:
    #     state.zoom *= 0.9
    # elif key == GLUT_KEY_PAGE_DOWN:
    #     state.zoom *= 1.1

    glutPostRedisplay()

    
    

def keyboard(key, x, y):

    # 
    # light_control.handle_light_keys(key)
    modifiers = glutGetModifiers()
    is_shift_active = modifiers == GLUT_ACTIVE_SHIFT
    # print(f"modifiers = {modifiers}")
    #camera.handle_camera_keys(key)

    # key es bytes
    b = key
    sound = None
    if b == b'h' or b == b'H':
        state.show_instructions = not state.show_instructions
    elif b == b'w' or b == b'W':
        if state.camera_mode == 2:
            # print("w pressed")
            camera.calc_keys_movement_camera("W")
    elif b == b'a' or b == b'A':
        if state.camera_mode == 2:
            camera.calc_keys_movement_camera("A")
    elif b == b's' or b == b'S':
        if state.camera_mode == 2:
            camera.calc_keys_movement_camera("S")
    elif b == b'd' or b == b'D':
        if state.camera_mode == 2:
            camera.calc_keys_movement_camera("D")
    elif b == b' ':
        if state.camera_mode == 2:
            camera.calc_keys_movement_camera(" ")
    elif b == b'z':
        if state.camera_mode == 2:
            camera.calc_keys_movement_camera("SHIFT")

    elif b == b'1':
        state.expression = state.EXPRESSION_1
        state.selected_scene = state.scenes_dict[state.EXPRESSION_1]
        sound = state.sounds[state.EXPRESSION_1]
    elif b == b'2':
        state.expression = state.EXPRESSION_2
        state.selected_scene = state.scenes_dict[state.EXPRESSION_2]
        sound = state.sounds[state.EXPRESSION_2]
    elif b == b'3':
        state.expression = state.EXPRESSION_3
        state.selected_scene = state.scenes_dict[state.EXPRESSION_3]
        sound = state.sounds[state.EXPRESSION_3]
    elif b == b'4':
        state.expression = state.EXPRESSION_4
        state.selected_scene = state.scenes_dict[state.EXPRESSION_4]
        sound = state.sounds[state.EXPRESSION_4]
    elif b == b'5':
        state.expression = state.EXPRESSION_5
        state.selected_scene = state.scenes_dict[state.EXPRESSION_5]
        sound = state.sounds[state.EXPRESSION_5]
    elif b == b'6':
        state.expression = state.EXPRESSION_6
        state.selected_scene = state.scenes_dict[state.EXPRESSION_6]
        sound = state.sounds[state.EXPRESSION_6]
    elif b == b'7':
        state.expression = state.EXPRESSION_6
        state.selected_scene = state.scenes_dict[state.EXPRESSION_6]
        sound = state.sounds[state.EXPRESSION_6]
    elif b == b'0':
        state.expression = state.EXPRESSION_0  
        state.selected_scene = state.scenes_dict[state.EXPRESSION_0]
        sound = state.sounds[state.EXPRESSION_0]
    
    # Mover objeto seleccionado individualmente
    elif b == b'j':  # Mueve el cubo (izquierda)
        state.selected_object["pos"][0] -= 0.3
    elif b == b'l':  # Mueve el cubo (derecha)
        state.selected_object["pos"][0] += 0.3
    elif b == b'i':  # Mueve la esfera (adelante)
        state.selected_object["pos"][2] -= 0.3
    elif b == b'k':  # Mueve la esfera (atrás)
        state.selected_object["pos"][2] += 0.3
    elif b == b'p':
        state.is_music_on = not state.is_music_on
        audio.play_music()
    elif b == b'+':
        state.show_more_info = not state.show_more_info
        
    elif b == b'o':  
        change_objects()

    # elif b == b' ':
    #     state.limit_collision_active = not state.limit_collision_active
    #     print("Colisión con los límites del escenario:", state.limit_collision_active)

    elif b == b'c' or b == b'C':
        s = state.camera_mode
        if s == 0:
            state.camera_mode += 1 
        elif s == 1:
            state.camera_mode += 1 
            glutSetCursor(GLUT_CURSOR_NONE)
        else:
            glutSetCursor(GLUT_CURSOR_RIGHT_ARROW)
            state.camera_mode = 0
        
    #regresa  valor total de vidas
    elif b == b'r':
        state.collision_state["active"] = False
        state.collision_state["timer"] = 0
        state.health = 100
        state.reaction_type = None
        state.reaction_timer = 0
        state.chick_x = 0.0
        state.chick_y = 0.0
        state.rotate_x = 0.0
        state.rotate_y = 0.0
        state.selected_object = state.objects[0]
    # elif b == b'n':
    #     state.color_mode = (state.color_mode + 1) % 2
    # elif b == b'l':  # alterna modos de luz
    #     state.light_mode = (state.light_mode + 1) % 3
    # # elif b == b's':
    # #     state.shading_mode = (state.shading_mode + 1) % 3
    # elif b == b'm':
    #     state.use_material = not state.use_material
    elif key == b'\x1b':  # ESC para salir
        glutLeaveMainLoop()
        sys.exit(0)
    
    if sound != None:
        sound.play()

    glutPostRedisplay()