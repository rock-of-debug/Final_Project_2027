"""
    Owen Evoy-Fuller
    2026-12-02
    Map Editor
"""

from src.ui import UI_Manager, Rect_Element, Button_Shape

import pygame

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
TITLE = "Level Editor"

STATE = "Menu"

def menu(): ...
def editing(): ...

class Editor:
    def __init__(self):
        """"""

        # Format
        # {
        #   "name":..., "img_path":...,"rect":[n1,n2,n3,n4]
        #}
        self.sprite_container = {}
        self.images = {}

        self.objects = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()

        self.start_position = [0, 0]

        self.camera_pos = [0, 0]

    def start_new_edit(self):
        for e in self.sprite_container:
            name = self.sprite_container[e]["name"]
            img_path = self.sprite_container[e]["image_path"]
            self.images[name] = pygame.image.load(img_path)

    def draw(self, surface):
        for obj in self.objects.sprites():
            surface.blit(obj.image, [obj.rect.x - self.camera_pos[0], obj.rect.y - self.camera_pos[1]])

        for ent in self.enemies.sprites():
            surface.blit(ent.image, [ent.rect.x - self.camera_pos[0], ent.rect.y - self.camera_pos[1]])




class SpriteObject(pygame.sprite.Sprite):
    def __init__(self, rect, img):
        super().__init__()
        self.rect = rect
        self.image = img





def get_editor_setup() -> Editor:
    editor = Editor()
    sprite_amount = int(input("Enter the amount of entities to add: ").strip())

    for i in range(sprite_amount):
        print("[ New Sprite ]")
        name = input("Sprite Name: ")
        img_path = input("Image Path: ")
        sprite_rect_x = input("Sprite \"Default\" Size (x): ")
        sprite_rect_y = input("Sprite \"Default\" Size (y): ")
        sprite_rect_w = input("Sprite \"Default\" Size (w): ")
        sprite_rect_h = input("Sprite \"Default\" Size (h): ")

        editor.sprite_container[i] = {
            "name" : name,
            "image_path" : img_path,
            "rect" : [sprite_rect_x, sprite_rect_y, sprite_rect_w, sprite_rect_h]
        }

    return editor





screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()

running = True

ui_manager = UI_Manager()
editor = Editor()





def start_button_clicked():
    global editor, ui_manager
    ui_manager.clear()

    # Tell user to check terminal/cli
    screen.fill((0, 0, 0)) 
    text = ui_manager.font.render("CLI active... Waiting for response... Window will continue after... ", True, (255, 255, 255))

    screen.blit(text, [0, 0])
    pygame.display.flip()

    # Get data
    if input("Create New Level? (y/n): ").lower() == "y": editor = get_editor_setup()
    else: editor = Editor()

    editing()




def menu():
    global ui_manager, STATE
    STATE = "Menu"
    ui_manager.clear()
    start_button = Button_Shape([50, 50], [200, 200], "Enter Editor?", (255, 0, 0), (0, 255, 0), start_button_clicked)

    ui_manager.elements.append(start_button)





def editing():
    global ui_manager, editor, STATE
    editor.start_new_edit()

    def add_object():
        global editor
        mouse_pos = pygame.mouse.get_pos()
        img = editor.images[editor.sprite_container[0]["name"]]
        editor.objects.add(SpriteObject(pygame.Rect(mouse_pos[0] + editor.camera_pos[0], mouse_pos[1] + editor.camera_pos[1], img.get_width(), img.get_height()), img))

    ui_manager.clear()
    add_object_button = Button_Shape([15, 50], [75, 50], "Add Object", (255, 0, 0), (0, 255, 0), add_object)
    
    ui_manager.elements.append(add_object_button)

    STATE = "Edit"




menu()



while running:
    dt = clock.tick(FPS) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        ui_manager.update_events(event)

    ui_manager.update(dt)

    if STATE.lower() == "menu":
        pass
    elif STATE.lower() == "edit":
        pass


    screen.fill((255,255,255)) 

    if STATE.lower() == "menu":
        pass
    elif STATE.lower() == "edit":
        editor.draw(screen)

    ui_manager.draw(screen)
    pygame.display.flip()

pygame.quit()
