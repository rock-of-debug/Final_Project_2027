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

# --- Global constants ---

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


# --- Helper functions minigames can use ---

def make_font(size, bold=False):
    """ Make a font. Create fonts once (in __init__), not every frame. """
    return pygame.font.SysFont("Calibri", size, bold, False)


def draw_text(surface, text, font, color, x, y, centered=False):
    """ Draw text on the surface. If centered is True, (x, y) is the
        middle of the text instead of the top left corner. """
    text_image = font.render(text, True, color)
    if centered:
        x = x - text_image.get_width() // 2
        y = y - text_image.get_height() // 2
    surface.blit(text_image, [x, y])


def make_placeholder(width, height, color):
    """ A plain colored box, used when an image file is missing. """
    image = pygame.Surface([width, height])
    image.fill(color)
    return image


def load_image(filename, width=50, height=50, color=GRAY):
    """ Load a picture. Black is made see-through.
        If the file can't be loaded, return a colored box of the given size
        so the game still runs. """
    try:
        image = pygame.image.load(filename).convert()
        image.set_colorkey(BLACK)
        return image
    except FileNotFoundError:
        print("Could not find image:", filename)
    except pygame.error:
        print("Could not load image:", filename)
    return make_placeholder(width, height, color)


def load_sound(filename):
    """ Load a sound. Returns None if the file or the sound card
        can't be used. Play it with play_sound(). """
    try:
        return pygame.mixer.Sound(filename)
    except FileNotFoundError:
        print("Could not find sound:", filename)
    except pygame.error:
        print("Could not load sound:", filename)
    return None


def play_sound(sound):
    """ Play a sound from load_sound(). Does nothing if it is None. """
    if sound is not None:
        sound.play()
