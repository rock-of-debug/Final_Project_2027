"""
    Elijah Persaud
    2026-12-01
    Entity Manager
"""

import pygame

from src import settings as s


class EntityManager:
    def __init__(self):
        self.entity_group = pygame.sprite.Group()
        self.gravity = s.GRAVITY

    def update(self, level_map, dt):
        collision_group = level_map.objects

        for entity in self.entity_group.sprites():
            # Input / momentum first, so it uses last frame's on_ground
            entity.update(dt)

            # ---- Vertical ----
            entity.vel[1] = min(entity.vel[1] + self.gravity * dt, s.MAX_FALL_SPEED)
            entity.pos[1] += entity.vel[1] * dt
            entity.sync_rect()

            objsY = pygame.sprite.spritecollide(entity, collision_group, False)
            if len(objsY) > 0:
                # Up: hit the bottom of the lowest object
                if entity.vel[1] < 0:
                    entity.pos[1] = max(o.rect.bottom for o in objsY)
                # Down: land on the highest object
                elif entity.vel[1] > 0:
                    entity.pos[1] = min(o.rect.top for o in objsY) - entity.rect.h
                entity.vel[1] = 0
                entity.sync_rect()

            # ---- Horizontal ----
            entity.pos[0] += entity.vel[0] * dt
            entity.sync_rect()

            objsX = pygame.sprite.spritecollide(entity, collision_group, False)
            if len(objsX) > 0:
                # Left
                if entity.vel[0] < 0:
                    entity.pos[0] = max(o.rect.right for o in objsX)
                # Right
                elif entity.vel[0] > 0:
                    entity.pos[0] = min(o.rect.left for o in objsX) - entity.rect.w
                # Hitting an obstacle stops all momentum
                entity.vel[0] = 0
                entity.sync_rect()

            # ---- Ground check ----
            # Look 1 pixel below the entity so standing still counts as grounded
            entity.on_ground = False
            if entity.vel[1] >= 0:
                feet = entity.rect.move(0, 1)
                if any(feet.colliderect(o.rect) for o in collision_group):
                    entity.on_ground = True
                    entity.vel[1] = 0
                    entity.pos[1] = entity.rect.y

            # ---- Hazards ----
            if any(entity.rect.colliderect(h.rect) for h in level_map.hazards):
                entity.apply_hazard(dt)

    def draw(self, surface, camera_x):
        for entity in self.entity_group:
            surface.blit(entity.image, entity.rect.move(-camera_x, 0))
