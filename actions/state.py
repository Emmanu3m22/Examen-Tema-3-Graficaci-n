# state.py
# Contiene el estado global compartido entre módulos

from pathlib import Path

# Textura
cube_texture_id = None


EXPRESSION_1 = "angry"
EXPRESSION_2 = "preoccupied"
EXPRESSION_3 = "crazy"
EXPRESSION_4 = "sad"
EXPRESSION_5 = "blushing"
EXPRESSION_6 = "admiring"
EXPRESSION_7 = "dead"
EXPRESSION_0 = "neutral"

selected_scene = 0

scenes_dict = {
    EXPRESSION_0: 0
   ,EXPRESSION_1: 1
   ,EXPRESSION_2: 2
   ,EXPRESSION_3: 3
   ,EXPRESSION_4: 4
   ,EXPRESSION_5: 5
   ,EXPRESSION_6: 6
   ,EXPRESSION_7: 7
}
# Valores originales
ORIGINAL_CHICK_POS = (0.0,0.0,0.0)
ORIGINAL_CAM_POS = (ORIGINAL_CHICK_POS[0],ORIGINAL_CHICK_POS[1] - 5.0 ,ORIGINAL_CHICK_POS[2] + 8.0)
ORIGINAL_CAM_ROT = ()

# textura de escenario
scene_textures = {
    "floor": None,
    "ceiling": None,
    "front": None,
    "back": None,
    "left": None,
    "right": None
}



scenes = [
        {
        "floor": None,
        "ceiling": None,
        "front": None,
        "back": None,
        "left": None,
        "right": None
    } for i in range(7)
]


# Límite del escenario en coordenadas (X, Y, Z)
scene_bounds = {
    "x": (-15, 15),
    "y": (0, 15),
    "z": (-15, 15)
}

limit_collision_active = False

rot_x = 0
rot_y = 0
rot_z= 0

# Cámara / entrada
zoom = 10.0#-15.0
rotate_x = 0.0#20.0
rotate_y = 0.0#-30.0
mouse_down = False
last_mouse_x = 0
last_mouse_y = 0
last_x = 0
last_y = 0

# Movimiento / escena
chick_x = 0.0
chick_z = 0.0
objects_offset = 0.0
walking = False

# Colisión
collision_state = {"active": False, "timer": 0, "duration": 30}

# Objetos en escena
"""
objects = [
    {"type": "cube", "pos": -5.0, "size": 1.0},
    {"type": "sphere", "pos": -10.0, "size": 0.7},
    {"type": "cylinder", "pos": -15.0, "size": 0.8}
]
"""
objects = [
    {"type": "cube", "pos": [ -2.0, 1.0, 3.0 ], "size": 0.6},      # X, Z
    {"type": "sphere", "pos": [ 0.0, 1.0,-3.0 ], "size": 0.7},
    {"type": "cylinder", "pos": [ 2.0, 1.0, 5.0 ], "size": 0.5}
]

selected_object = objects[0]

# Vida
health = 100

# Animaciones
animation_angle = 0.0
animation_frame_rate = 16
tail_angle = 0.0
blink_timer = 0.0
expression = "neutral"  # happy, sad, surprised, neutral

# Reacciones
reaction_type = None
reaction_timer = 0
reaction_duration = 30

# UI / modos
show_instructions = False
show_more_info = False
color_mode = 0
light_mode = 0
shading_mode = 1
use_material = False

# Luz
light_pos = [5.0, 10.0, 10.0, 1.0]
light_color = [1.0, 1.0, 1.0, 1.0]

# Sonidos cargados (rellenado por audio.py)
sounds = {
    EXPRESSION_0: None,
    EXPRESSION_1: None,
    EXPRESSION_2: None,
    EXPRESSION_3: None,
    EXPRESSION_4: None,
    EXPRESSION_5: None,
    EXPRESSION_6: None,
}

general_sound = None

is_music_on = False

# Misc

assets_path = Path(__file__).parent.parent / "resources"# carpeta donde van texturas y sonidos


# Posición del zorro
chick_x = 0.0
chick_z = 0.0

# Velocidad de movimiento
chick_speed = 0.2

# Dirección de la cámara (tercera persona)
camera_mode = 0
# 0 = follow
# 1 = cámara estática
# 2 = cámara independiente


