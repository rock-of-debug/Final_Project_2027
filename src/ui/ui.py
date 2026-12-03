"""
    Owen Evoy-Fuller
    2026-12-02
    UI Class
"""

import pygame

class UI_Manager:
    font = None

    def __init__(self):
        UI_Manager.font = pygame.font.Font()
        self.elements = []

    def clear(self):
        self.elements = []

    def update_events(self, event):
        pass

    def update(self, dt):
        self._update(self.elements, dt)

    def draw(self, surface):
        self._draw(self.elements, surface)


    def _update(self, elements, dt):
        for element in elements:
            element.update(dt)
            self._update(element.children, dt)

    def _draw(self, elements, surface):
        for element in elements:
            element.draw(surface)
            self._draw(element.children, surface)


