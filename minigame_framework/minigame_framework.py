"""
    Elijah Persaud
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
        Event: Start  -> Minigame.open()
        Event: Update -> Minigame.event(), Minigame.update(), Minigame.draw()
        Event: Close  -> Minigame.close()

    How to use this library (main.py does this):
        1. Call pygame.init() and make the screen FIRST, so fonts and
           images can be made when the minigames are created.
        2. Make a MinigameManager.
        3. Add each minigame with manager.add_minigame().
           The first one added (index 0) is the menu, if you have one.
        4. Call manager.start() once.
        5. Every frame, call manager.event(event) for each event,
           then manager.update(dt), then manager.draw(screen).
"""

import pygame


# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
DARK_GRAY = (40, 40, 40)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# Screen dimensions (must match self.size in main.py)
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600


class Minigame:
    """
        Superclass, subclasses inherit all minigame functionality.

        Override the methods below in your own minigame class.
        Remember to call super().__init__() in your __init__.
    """

    def __init__(self):
        # Set by MinigameManager.add_minigame(). Lets a minigame switch
        # to other minigames.
        self.manager = None

        # Shown in the menu.
        self.name = "Minigame"

        # Used by the default draw() method. None means don't fill,
        # so whatever main.py drew underneath shows through.
        self.background_color = None

    def update(self, dt):
        """ Called once per frame. dt is the seconds since the last frame.
            Move things by (speed * dt) so speed is in pixels per second. """
        pass

    def draw(self, surface: pygame.Surface):
        """ Gives the program the entire screen surface. """
        if self.background_color is not None:
            surface.fill(self.background_color)

    def event(self, event_data: pygame.event.Event):
        """ Called once for every event (key press, mouse click, etc.). """
        pass

    def open(self):
        """ Code executed upon the opening of this minigame. """
        pass

    def close(self):
        """ Code executed upon the closing of this minigame. """
        pass

    # --- Helper methods every minigame gets for free ---

    def switch_to(self, index):
        """ Close this minigame and open the one at this index. """
        self.manager.switch_to(index)

    def back_to_menu(self):
        """ Close this minigame and open the menu (index 0). """
        self.manager.switch_to(self.manager.menu_index)

    def quit_program(self):
        """ Ask the program to close, the same as clicking the window's X. """
        pygame.event.post(pygame.event.Event(pygame.QUIT))