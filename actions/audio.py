# audio.py
import pygame
from actions import state
import os

def init_audio():
    pygame.mixer.init()
    # load sounds with safe fallback
    def load(name):
        path = os.path.join(state.assets_path, "sounds",name)
        try:
            return pygame.mixer.Sound(path)
        except Exception as e:
            print("Error cargando sonido", path, e)
            return None

    state.sounds["cube"] = load("sound1.mp3")#_cube.wav")
    state.sounds["sphere"] = load("sound2.mp3")#_sphere.wav")
    state.sounds["cylinder"] = load("sound3.mp3")#_cylinder.wav")
    state.sounds[state.EXPRESSION_0] = load("chick.mp3")
    state.sounds[state.EXPRESSION_1] = load("rock.mp3")
    state.sounds[state.EXPRESSION_2] = load("worry.mp3")
    state.sounds[state.EXPRESSION_3] = load("crazy.mp3")
    state.sounds[state.EXPRESSION_4] = load("sad.mp3")
    state.sounds[state.EXPRESSION_5] = load("love.mp3")
    state.sounds[state.EXPRESSION_6] = load("wow.mp3")

    state.general_sound = load("song.mp3")

def play_music():
    if state.is_music_on:
        state.general_sound.play()
    else:
        state.general_sound.stop()
