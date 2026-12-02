"""
    Owen Evoy-Fuller
    2026-12-01
    Map System
"""

import pygame
import random

from src import settings as s

class Map:
    def __init__(self):
        self.assets = [
            [pygame.image.load("assets/images/grass.png"), 96, 64]
        ]

        self.objects = pygame.sprite.Group()

        #self.mountains = [None for i in range(s.MOUNTAIN_RANGE*2)]

        for i in range(300):
            self.objects.add(MapObject(pygame.Rect(s.MOUNTAIN_DIMENSION * i, random.randrange(150, 165), random.randrange(s.MOUNTAIN_DIMENSION-s.MOUNTAIN_DIMENSION_DIFF, s.MOUNTAIN_DIMENSION), 300), self.assets[0][0]))

    def draw(self, screen, camera_x):
        for obj in self.objects.sprites():
            screen.blit(obj.image, [obj.rect.x - camera_x, obj.rect.y])

    def update(self, camera_x, dt):
        pass
        #self.objects.empty()

        #for i in range(s.MOUNTAIN_RANGE*2):
        #    if self.mountains[i] == None:
        #        self.mountains[i] = MapObject(pygame.Rect(camera_x + ((i-s.MOUNTAIN_RANGE)*s.MOUNTAIN_DIMENSION), random.randrange(160, 180), random.randrange(s.MOUNTAIN_DIMENSION-s.MOUNTAIN_DIMENSION_DIFF, s.MOUNTAIN_DIMENSION), random.randrange(200, 400)), self.assets[0][0])
        #    else:
        #        if self.mountains[i].rect.x < camera_x - (s.MOUNTAIN_DIMENSION * s.MOUNTAIN_RANGE) or self.mountains[i].rect.x > camera_x + (s.MOUNTAIN_DIMENSION * s.MOUNTAIN_RANGE):
        #            p = self.mountains.pop(i)
        #            self.mountains.append(None)
        #        else:
        #            self.objects.add(self.mountains[i])


        

class MapObject(pygame.sprite.Sprite):
    def __init__(self, rect, image):
        super().__init__()
        self.rect = rect

        self.image = pygame.transform.scale(image, (self.rect.w, self.rect.h))