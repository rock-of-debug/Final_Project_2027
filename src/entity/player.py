"""
    Elijah Persaud
    2026-12-01
    Player
"""

from .entity import Entity

import pygame

from src import settings as s


class Player(Entity):
    def __init__(self, x, y, w, h, image):
        super().__init__(pygame.Rect(x, y, w, h), image, s.PLAYER_HEALTH)
        self.accel = s.PLAYER_ACCEL * s.PIXELS_PER_METER          # px/s^2
        self.max_speed = s.PLAYER_MAX_SPEED * s.PIXELS_PER_METER  # px/s

    @property
    def speed(self):
        """Horizontal speed in m/s (negative when moving left)."""
        return self.vel[0] / s.PIXELS_PER_METER

    def update(self, dt):
        if self.health <= 0: return

        keys = pygame.key.get_pressed()
        right = keys[pygame.K_RIGHT] or keys[pygame.K_d]
        left = keys[pygame.K_LEFT] or keys[pygame.K_a]
        jump = keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]

        # Momentum: holding a key gradually builds speed, letting go keeps it
        if right and not left:
            self.vel[0] = min(self.vel[0] + self.accel * dt, self.max_speed)
        elif left and not right:
            self.vel[0] = max(self.vel[0] - self.accel * dt, -self.max_speed)

        if jump and self.on_ground:
            self.vel[1] = -s.JUMP_SPEED
            self.on_ground = False

        # Gravity slightly slows momentum while in the air
        if not self.on_ground:
            self.vel[0] *= max(0.0, 1 - s.AIR_DRAG * dt)

        if abs(self.vel[0]) < Entity.velocity_margin:
            self.vel[0] = 0

    def apply_hazard(self, dt):
        # Hazards slow momentum down
        self.vel[0] *= max(0.0, 1 - s.HAZARD_DRAG * dt)
