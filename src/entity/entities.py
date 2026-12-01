"""
    Elijah Persaud
    2026-12-01
    Entity Manager
"""

import pygame

class EntityManager:
    def __init__(self):
        self.entity_group = pygame.sprite.Group()
        self.gravity = 25

    def update(self, collision_group, dt):
        for entity in self.entity_group.sprites():

            entity.vel[1] += self.gravity
            entity.rect.y += entity.vel[1] * dt
            objsY = pygame.sprite.spritecollide(entity, collision_group, True)

            if len(objsY) > 0:
                obj = objsY[0]
                # Up
                if entity.vel[1] < 0: entity.rect.y = obj.rect.y + obj.rect.h
                # Down
                elif entity.vel[1] > 0: entity.rect.y = obj.rect.y - entity.rect.h
                entity.vel[1] = 0

                for o in objsY:
                    collision_group.add(o)


            entity.rect.x += entity.vel[0] * dt
            objsX = pygame.sprite.spritecollide(entity, collision_group, True)

            if len(objsX) > 0:
                obj = objsX[0]
                # Left
                if entity.vel[0] < 0: entity.rect.x = obj.rect.x + obj.rect.w
                # Right
                elif entity.vel.x > 0: entity.rect.x = obj.rect.x - entity.rect.w 
                entity.vel[0] = 0

                for o in objsX:
                    collision_group.add(o)
                
            entity.update(dt)

    def draw(self, surface):
        self.entity_group.draw(surface)
