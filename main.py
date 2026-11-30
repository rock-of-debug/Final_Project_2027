"""
    Owen Evoy-Fuller,
    Elijah Persaud,
    Eliza Hasnat

    2026-11-02
    Final Project
"""

import pygame
import pygame_gui

from src.minigame_framework import MinigameManager, Minigame

from src.minigames.keyboard_warrior import KeyboardWarrior

pygame.init()

Minigames = [
    KeyboardWarrior
]

class Game: 
    def __init__(self):
        self.size=(800,600)
        self.screen = pygame.display.set_mode(self.size)
        pygame.display.set_caption("Rhythm")

        self.font = pygame.Font()
        self.clock = pygame.time.Clock()
        self.fps = 60
        self.running = True

        self.minigame_manager = MinigameManager()
        self.minigame_manager.add_minigame(Minigames[0]())
        self.minigame_manager.start()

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
            self.minigame_manager.event(event)


    def update(self, dt):
        self.minigame_manager.update(dt)

    def draw(self, dt):
        self.screen.fill((255,255,255))
        self.minigame_manager.draw(self.screen)
        pygame.display.flip()


game = Game()
game.run()
del game

pygame.quit()