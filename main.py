"""
    Owen Evoy-Fuller,
    Elijah Persaud,
    Eliza Hasnat

    2026-11-02
    Final Project
"""

import pygame
import pygame_gui

from src.minigame_framework import MinigameFramework, Minigame


pygame.init()

class Game: 
    def __init__(self):
        self.size=(1280,800)
        self.screen = pygame.display.set_mode(self.size)
        pygame.display.set_caption("Rhythm")

        self.font = pygame.Font()
        self.clock = pygame.time.Clock()
        self.fps = 60
        self.running = True

    def run(self):
        while self.running:
            dt = self.clock.tick(self.fps) / 1000

            self.handle_events()
            self.update(dt)
            self.draw(dt)
                

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False


    def update(self, dt):
        pass

    def draw(self, dt):
        self.screen.fill((255,255,255))
        pygame.display.flip()


game = Game()
game.run()
del game

print("Program Finished")
pygame.quit()