"""
    Elijah Persaud
    2026-12-01
    Player
"""

from .entity import Entity

import pygame


class Player(Entity):
    def __init__(self, x, y, w, h, image):
        super().__init__(pygame.Rect(x, y, w, h), image)
        self.vel = [0, 0]
        self.friction = 0.8

    def update(self, dt):
        self.vel[0] *= self.friction # X friction, not y because of gravity
        for i in range(2):
            if abs(self.vel[i]) < Entity.velocity_margin: self.vel[i] = 0
