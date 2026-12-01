

import pygame

class Map:
    def __init__(self):
        self.objects = pygame.sprite.Group()

    def draw(self, screen):
        self.objects.draw(screen)

class MapObject(pygame.sprite.Sprite):
    def __init__(self, rect, image):
        super().__init__()
        self.rect = rect

        self.image = pygame.transform.scale(image, (self.rect.w, self.rect.h))
