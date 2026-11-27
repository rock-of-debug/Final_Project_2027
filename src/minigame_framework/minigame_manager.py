"""
    Elijah Perchode
    2026-11-27
    Minigame Framwork Manager

    This library manages minigames, through commands from the programmer.
"""

import pygame

class MinigameFramework:
    def __init__(self):
        self.active_minigames = []
        