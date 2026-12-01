"""
    Elijah Perchode
    2026-11-27
    Minigame Framwork Manager

    This library manages minigames, through commands from the programmer.
"""

import pygame

class MinigameManager:
    """
        Keeps the list of minigames and which one is open.
        main.py owns the window, clock and loop, and passes each
        event, update and draw to the manager, which passes them on
        to the minigame that is open.
    """

    def __init__(self):
        # Every minigame added, in order. Index 0 is the menu.
        self.minigames = []
        self.menu_index = 0

        # The minigame that is open right now.
        self.current = None
        self.current_index = -1

    def add_minigame(self, minigame):
        """ Add a minigame and return the index used to switch to it. """
        minigame.manager = self
        self.minigames.append(minigame)
        return len(self.minigames) - 1

    def start(self, index=0):
        """ Open the first minigame. Call once, after adding minigames. """
        if len(self.minigames) == 0:
            print("Error: add at least one minigame before calling start()")
            return
        self.switch_to(index)

    def stop(self):
        """ Close the open minigame (Close event). """
        if self.current is not None:
            self.current.close()
        self.current = None
        self.current_index = -1

    def switch_to(self, index):
        """ Close the current minigame (Close event) and open a new one
            (Start event). """
        if index < 0 or index >= len(self.minigames):
            print("Error: there is no minigame at index", index)
            return

        if self.current is not None:
            self.current.close()

        self.current_index = index
        self.current = self.minigames[index]
        self.current.open()

    # --- Update event: main.py calls these every frame ---

    def event(self, event_data):
        if event_data.type == pygame.QUIT:
            # The program is closing, so run the Close event.
            self.stop()
        elif self.current is not None:
            self.current.event(event_data)

    def update(self, dt):
        # Do not let a long pause (like dragging the window)
        # make things jump across the screen.
        if dt > 0.1:
            dt = 0.1

        if self.current is not None:
            self.current.update(dt)

    def draw(self, surface):
        if self.current is not None:
            self.current.draw(surface)

