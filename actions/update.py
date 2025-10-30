# update.py
from OpenGL.GLUT import *
from actions import state
from characters.objects import check_collisions


def enforce_scene_bounds():
    if not state.limit_collision_active:
        return

    x_min, x_max = state.scene_bounds["x"]
    z_min, z_max = state.scene_bounds["z"]

    # Limitar zorro
    state.fox_x = max(x_min, min(x_max, state.fox_x))
    state.fox_z = max(z_min, min(z_max, state.fox_z))

    # Limitar objetos (solo si se mueven)
    for obj in state.objects:
        pos_z = obj["pos"] + state.objects_offset
        if pos_z < z_min:
            obj["pos"] = z_min - state.objects_offset
        elif pos_z > z_max:
            obj["pos"] = z_max - state.objects_offset

def update(value):
    if state.walking:
        state.animation_angle += 0.15
        state.tail_angle += 0.08
        state.blink_timer += 0.05

    if state.reaction_type:
        state.reaction_timer += 1
        if state.reaction_timer >= state.reaction_duration:
            state.reaction_type = None
            state.reaction_timer = 0

    check_collisions()

    if state.collision_state["active"]:
        state.collision_state["timer"] += 1
        if state.collision_state["timer"] > state.collision_state["duration"]:
            state.collision_state["active"] = False

    enforce_scene_bounds()
    glutPostRedisplay()
    glutTimerFunc(state.animation_frame_rate, update, 0)