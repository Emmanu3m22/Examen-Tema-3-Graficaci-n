from actions import state
from characters import objects

def draw_objects():
    obj = state.selected_object
    if obj["type"] == "cube":
        objects.draw_cube(obj["pos"])
    elif obj["type"] == "cylinder":
        objects.draw_cylinder_collision(obj["pos"])
    elif obj["type"] == "sphere":
        objects.draw_sphere_collision(obj["pos"])

def change_objects():
    index = -1
    length =len(state.objects)
    for i in range(length):
        if state.objects[i] == state.selected_object:
            index = i
            break
    if index == length-1:
        state.selected_object = state.objects[0]
    else:
        state.selected_object = state.objects[i+1]