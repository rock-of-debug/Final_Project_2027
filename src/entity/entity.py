"""
    Elijah Persaud
    2026-12-01
    Entity
"""


import pygame

class Entity(pygame.sprite.Sprite):
    velocity_margin = 0.2

    def __init__(self, rect, image):
        super().__init__()

        self.rect = rect
        self.image = image