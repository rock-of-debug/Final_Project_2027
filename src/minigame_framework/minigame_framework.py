"""
    Elijah Perchode
    2026-11-27
    Minigame Framework

    This library contains all code used to create and manage minigames 
    for Final_Project_2027.

    The following code is meant to:
        - Manage minigame state.
        - Allow for drawing commands to be executed from a minigame.
    
    Code has a few events:
        First, the code will use a class to store events, minigames 
        derive from class Minigame.

    All Events the code will use:
        Event: Start 
        Event: Update
        Event: Close
"""

import pygame

class Minigame:
    """
        Superclass, subclasses inherit all minigame functionality.

    """

    def __init__(self): 
        pass
        
    def update(self, dt):
        """ Will update as meany times as it wants per frame. """
        pass

    def draw(self, surface: pygame.Surface):
        """ Gives the program the entire screen surface. """
        pass

    def event(self, event_data: pygame.event.Event):
        pass

    def open(self):
        """ Code executed upon the opening of this minigame. """
        pass

    def close(self):
        """ Code executed upon the closing of this minigame. """
        pass
