# init_gl.py
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
from actions.textures import load_texture
from actions import state
from actions import textures


def init_iluminacion():
    glClearColor(0.5, 0.8, 1.0, 1.0)
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_NORMALIZE)
    
    # Configurar la matriz de modelado inicial
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # Iluminación
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_COLOR_MATERIAL)
    glLightModelfv(GL_LIGHT_MODEL_AMBIENT, [0.3, 0.3, 0.3, 1.0])

    glLightfv(GL_LIGHT0, GL_POSITION, state.light_pos)
    glLightfv(GL_LIGHT0, GL_AMBIENT,  [0.2, 0.2, 0.2, 1.0])
    glLightfv(GL_LIGHT0, GL_DIFFUSE,  [1.0, 1.0, 1.0, 1.0])
    glLightfv(GL_LIGHT0, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])

    glMaterialfv(GL_FRONT, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])
    glMaterialf(GL_FRONT, GL_SHININESS, 64.0)

    glShadeModel(GL_SMOOTH)

    # # Cargar textura del cubo (si existe)
    # try:
    #     state.cube_texture_id = load_texture(state.assets_path, "cube_texture.jpg")
    # except Exception as e:
    #     print("No se pudo cargar la textura del cubo:", e)
    #     state.cube_texture_id = None

def init_scene_textures():
    base_path = os.path.join(state.assets_path, "images")
    tex_id_floor = textures.load_texture(base_path, "pasto.jpg")
    tex_id_ceiling = textures.load_texture(base_path, "cielo1.jpg")
    cont = 0
    for sc in state.scenes:
        tex_id_wall = 0
        sc["floor"]   = tex_id_floor
        sc["ceiling"] = tex_id_ceiling
        if cont == 0:
            tex_id_wall = textures.load_texture(base_path, "granja1.jpg")
        elif cont == 1:
            tex_id_wall = textures.load_texture(base_path, "fuego.jpg")
        elif cont == 2:
            tex_id_wall = textures.load_texture(base_path, "nublado.jpg")
        elif cont == 3:
            tex_id_wall = textures.load_texture(base_path, "setas.jpg")
        elif cont == 4:
            tex_id_wall = textures.load_texture(base_path, "humo.jpg")
        elif cont == 5:
            tex_id_wall = textures.load_texture(base_path, "amor.jpg")
        elif cont == 6:
            tex_id_wall = textures.load_texture(base_path, "estrellas1.jpg")

        sc["front"] = sc["back"] = sc["left"] = sc["right"] = tex_id_wall

        cont+=1


