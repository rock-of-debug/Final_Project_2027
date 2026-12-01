"""
    Elijah Perchode
    2026-11-27
    Minigame Framwork Manager

    This library manages minigames, through commands from the programmer.
"""

import pygame

class MinigameManager:
    def __init__(self):
        self.active_minigames = []
        self.update_rate = 1

    def add_minigame(self, minigame_instance):
        self.active_minigames.append(minigame_instance)

    def update(self, dt):
        for i in range(self.update_rate):
            for minigame in self.active_minigames:
                minigame.update(dt)
                
    def draw(self, surface):
        for minigame in self.active_minigames:
            minigame.draw(surface)

    def event(self, event_data):
        for minigame in self.active_minigames:
            minigame.event(event_data)

    def start(self):
        for minigame in self.active_minigames:
            minigame.open()

    def end(self):
        for minigame in self.active_minigames:
            minigame.close()