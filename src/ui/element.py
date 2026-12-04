"""
    Owen Evoy-Fuller
    2026-12-02
    Elements Class
"""

from .ui import UI_Manager

import pygame

class Element:
    def __init__(self, pos, size):
        self.children = []

        self.pos = pos
        self.size = size

    @property
    def rect(self):
        return pygame.Rect(self.pos[0], self.pos[1], self.size[0], self.size[1])

    def add_child(self, element):
        self.children.append(element)
        return element

    def update(self, dt): pass
    def draw(self, surface): pass


class Rect_Element(Element):
    def __init__(self, pos, size, color):
        super().__init__(pos, size)
        self.color = color

    def update(self, dt):
        pass

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)


class Button_Shape(Element):
    def __init__(self, pos, size, text, color1, color2, callback):
        """ 
            @arg color1 when the mouse is not hovering the button
            @arg color2 is when the mouse is hovering the button
        """
        super().__init__(pos, size)
        self.color1 = color1
        self.color2 = color2

        self.callback = callback

        self.text = text

        self.clicked = False

    @property
    def text(self):
        return self._text

    @text.setter
    def text(self, text):
        self._text = text
        self._rendered_text = UI_Manager.font.render(text, True, (0, 0, 0))
        
    def update(self, dt):
        mouse_pos = pygame.mouse.get_pos()
        mouse_down = pygame.mouse.get_pressed()[0]
        if self.rect.collidepoint(mouse_pos[0], mouse_pos[1]) and mouse_down and not self.clicked:
            self.callback()
        
        if mouse_down: self.clicked = True
        else: self.clicked = False
            
    
    def draw(self, surface):
        mouse_pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(mouse_pos[0], mouse_pos[1]):
            pygame.draw.rect(surface, self.color2, self.rect)
        else:
            pygame.draw.rect(surface, self.color1, self.rect)
        surface.blit(self._rendered_text, self.pos)