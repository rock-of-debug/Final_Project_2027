"""
    Owen Evoy-Fuller,
    Elijah Persaud,
    Eliza Hasnat

    2026-11-02
    Final Project
"""

import pygame
import pygame_gui

from src.entity import EntityManager, Player
from src.map import Map, MapObject

pygame.init()

PIXEL_ART_SCALE = 2

class Game: 
    def __init__(self):
        self.size=(800,600)
        self.surface = pygame.display.set_mode(self.size)

        self.screen = pygame.surface.Surface([self.size[0]//PIXEL_ART_SCALE, self.size[1]//PIXEL_ART_SCALE])
        pygame.display.set_caption("Elijah Poster")

        self.font = pygame.Font()
        self.clock = pygame.time.Clock()
        self.fps = 60
        self.running = True

        self.entity_manager = EntityManager()

        self.entity_manager.entity_group.add(Player(50, 50, 24, 48, pygame.image.load("assets/images/player.png")))

        self.map = Map()
        self.map.objects.add(MapObject(pygame.Rect(0, 200, 96, 64), pygame.image.load("assets/images/grass.png")))

    def run(self):
        while self.running:
            dt = self.clock.tick(self.fps) / 1000

            self.handle_events()
            self.update(dt)
            self.draw()
                

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False


    def update(self, dt):
        self.entity_manager.update(self.map.objects, dt)


    def draw(self):
        self.screen.fill((255,255,255))
        self.map.draw(self.screen)
        self.entity_manager.draw(self.screen)

        self.surface.blit(pygame.transform.scale(self.screen, self.surface.get_size()), [0, 0])
        pygame.display.flip()


game = Game()
game.run()
del game

pygame.quit()