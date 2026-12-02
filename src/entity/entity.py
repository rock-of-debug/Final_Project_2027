"""
    Elijah Persaud
    2026-12-01
    Entity
"""


import pygame

class Entity(pygame.sprite.Sprite):
    velocity_margin = 0.2

    def __init__(self, rect, image, health):
        super().__init__()

        self.rect = rect
        self.image = image
        self.health = health

        # Exact (float) position; rect is the rounded version used for collisions/drawing
        self.pos = [float(rect.x), float(rect.y)]
        self.vel = [0.0, 0.0]
        self.on_ground = False

    def sync_rect(self):
        self.rect.x = round(self.pos[0])
        self.rect.y = round(self.pos[1])

    def apply_hazard(self, dt):
        pass
