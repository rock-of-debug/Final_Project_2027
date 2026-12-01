"""
    Template minigame. Copy this file to start a new minigame.

    Steps:
        1. Copy this file and rename the file and the class.
        2. Change self.name.
        3. Fill in the methods. Delete any you don't need,
           the Minigame superclass already has empty versions.
        4. In main.py, import your class and add it to the Minigames list.

    This example is a box that bounces around the screen.
    Arrow keys make it go faster or slower.
"""

import pygame
from src.minigame_framework import Minigame, make_font, draw_text
from src.minigame_framework import WHITE, RED, GRAY, SCREEN_WIDTH, SCREEN_HEIGHT

BOX_SIZE = 50


class TemplateGame(Minigame):

    def __init__(self):
        """ Runs once, when the program starts.
            Make fonts, load images and sounds here. """
        super().__init__()
        self.name = "Bouncing Box (Template)"
        self.background_color = (25, 25, 25)

        self.font = make_font(24)

    def open(self):
        """ Start event: runs every time this minigame is chosen.
            Reset positions and scores here. """
        self.x = 100.0
        self.y = 100.0
        # Speed in pixels per second
        self.change_x = 200
        self.change_y = 150

    def close(self):
        """ Close event: runs when leaving this minigame. """
        pass

    def event(self, event_data):
        """ Runs once for each key press, mouse click, etc. """
        if event_data.type == pygame.KEYDOWN:
            if event_data.key == pygame.K_ESCAPE:
                self.back_to_menu()
            elif event_data.key == pygame.K_UP:
                self.change_x = self.change_x * 1.25
                self.change_y = self.change_y * 1.25
            elif event_data.key == pygame.K_DOWN:
                self.change_x = self.change_x * 0.8
                self.change_y = self.change_y * 0.8

    def update(self, dt):
        """ Update event: game logic, runs once per frame. """
        self.x += self.change_x * dt
        self.y += self.change_y * dt

        # Bounce off the edges
        if self.x < 0:
            self.x = 0
            self.change_x = -self.change_x
        if self.x > SCREEN_WIDTH - BOX_SIZE:
            self.x = SCREEN_WIDTH - BOX_SIZE
            self.change_x = -self.change_x
        if self.y < 0:
            self.y = 0
            self.change_y = -self.change_y
        if self.y > SCREEN_HEIGHT - BOX_SIZE:
            self.y = SCREEN_HEIGHT - BOX_SIZE
            self.change_y = -self.change_y

    def draw(self, surface):
        """ Update event: drawing, runs once per frame after update(). """
        super().draw(surface)  # Fills the background color

        pygame.draw.rect(surface, RED, [int(self.x), int(self.y), BOX_SIZE, BOX_SIZE])

        draw_text(surface, "Up/Down to change speed, Esc for menu", self.font, GRAY,
                  10, SCREEN_HEIGHT - 35)
        draw_text(surface, "Speed: {:.0f}, {:.0f}".format(self.change_x, self.change_y),
                  self.font, WHITE, 10, 10)
