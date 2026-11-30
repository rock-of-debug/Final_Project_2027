import pygame, pygame_gui
import pygame_gui.ui_manager

from functools import partial

pygame.init()

class Node:
    def __init__(self, pos, color, scancode):
        self.pos = pos
        self.color = color
        self.scancode = scancode

class KeboardWarriorData:
    def __init__(self, start_time, end_time):
        self.nodes = []
        self.types = {}

        self.start_time = start_time
        self.end_time = end_time

        self.pos_y = 0

    def draw(self, surface):
        for node in self.nodes:
            pygame.draw.circle(surface, node.color, [node.pos[0], node.pos[1] - self.pos_y], 15)

    def add_type(self, type_name, color, scancode, x):
        self.types[type_name] = {
            "color": color,
            "scancode" : scancode,
            "x" : x
        }

    def add_node(self, y, type_name):
        self.nodes.append(Node([self.types[type_name]["x"], y], self.types[type_name]["color"], self.types[type_name]["scancode"]))


class Game: 
    def __init__(self):
        self.size=(800,600)
        self.screen = pygame.display.set_mode(self.size)
        pygame.display.set_caption("Keyboard Warrior Editor")

        self.font = pygame.Font()
        self.clock = pygame.time.Clock()
        self.fps = 60
        self.running = True
        self.manager = pygame_gui.ui_manager.UIManager(self.size)

        self.keyboard_warrior_data = KeboardWarriorData(0, 0)
        self.new_game()

    def new_game(self):
        self.manager.clear_and_reset()

        pygame_gui.elements.UITextBox(
            html_text="Keyboard Warrior Editor",
            relative_rect=pygame.Rect(50, 20, 400, 50),
            manager=self.manager,
        )

        pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(50, 200, 100, 100),
            text="Start",
            manager=self.manager,
            command=partial(self.start_editing)
        )

        pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(50, 400, 100, 100),
            text="Get Node Types",
            manager=self.manager,
            command=partial(self.get_node_types)
        )

    def get_node_types(self):
        start_time = float(input("Start Time?: ").strip())
        end_time = float(input("End Time?: ").strip())

        self.keyboard_warrior_data.start_time = start_time
        self.keyboard_warrior_data.end_time = end_time

        print("""
            Format:
              x -> float
              color -> list[r,g,b] 
              key -> scancode, number
            """)
        
        print("Please Enter A List Of Types: ")
        d = "a"
        while d.lower() != "q":
            try:
                x = float(input("Enter X Pos: ").strip())
                r = float(input("Enter color -> r: ").strip())
                g = float(input("Enter color -> g: ").strip())
                b = float(input("Enter color -> b: ").strip())
                scancode = int(input("Enter color -> scancode: ").strip())
                d = input("Would you like to exit? S for this then quit, or q for quit?: ").strip()
                if d.lower() == "q": break
                elif d.lower() == "s": self.keyboard_warrior_data.add_type(len(self.keyboard_warrior_data.types), [r,g,b], scancode, x); break
            except: pass

        self.start_editing()

    def start_editing(self):
        self.manager.clear_and_reset()
        
        for type_name in self.keyboard_warrior_data.types:

            data = self.keyboard_warrior_data.types[type_name]
            pygame_gui.elements.UIButton(
                relative_rect=pygame.Rect(50, 300 + type_name * 65, 50, 50),
                text=str(data["scancode"]),
                manager=self.manager,
                command=partial(self.keyboard_warrior_data.add_node, self.keyboard_warrior_data.pos_y, type_name)
            )

    def run(self):
        while self.running:
            dt = self.clock.tick(self.fps) / 1000

            self.handle_events()
            self.update(dt)
            self.draw()
                

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            self.manager.process_events(event)


    def update(self, dt):
        self.manager.update(dt)

    def draw(self):
        self.screen.fill((255,255,255))

        self.manager.draw_ui(self.screen)
        pygame.display.flip()


game = Game()
game.run()
del game

pygame.quit()