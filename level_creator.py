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

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()

running = True

STATE = "Menu"

ui_manager = UI_Manager()
editor = None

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

        self.speed = 20
        self.camera_pos = [0, 0]
        self.current_object_held = None
        
        self.inspect_object = None
        self.ui_inspect_object = None

    def start_new_edit(self):
        for e in self.sprite_container:
            name = self.sprite_container[e]["name"]
            img_path = self.sprite_container[e]["image_path"]
            self.images[name] = pygame.image.load(img_path)

    def update(self, dt):
        global ui_manager
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.camera_pos[1] -= self.speed
        if keys[pygame.K_s]:
            self.camera_pos[1] += self.speed
            
        if keys[pygame.K_a]:
            self.camera_pos[0] -= self.speed
        if keys[pygame.K_d]:
            self.camera_pos[0] += self.speed

        mouse_down = pygame.mouse.get_pressed()
        mouse_pos = (pygame.mouse.get_pos()[0] + self.camera_pos[0], pygame.mouse.get_pos()[1] + self.camera_pos[1])

        if mouse_down[1]:
            self.current_object_held = None
        elif (mouse_down[0] or mouse_down[2]) and self.ui_inspect_object:
            self.current_object_held = None

        if (
            (mouse_down[0] or mouse_down[1] or mouse_down[2]) and self.current_object_held == None
            ):
            current_sprite = None
            
            
            for obj in self.objects.sprites():
                if obj.rect.collidepoint(mouse_pos):
                    current_sprite = obj
                
            if current_sprite == None:
                for enemy in self.objects.sprites():
                    if enemy.rect.collidepoint(mouse_pos):
                        current_sprite = enemy

            
            if (self.ui_inspect_object != None and not self.ui_inspect_object.clicked):
                if (current_sprite == None):
                    # Removes UI Element for the Inspect Object
                    if self.ui_inspect_object:
                        for i, u in enumerate(ui_manager.elements):
                            if u == self.ui_inspect_object:
                                ui_manager.elements.pop(i)
                        self.ui_inspect_object = None
                        self.inspect_object = None
                    self.inspect_object = None
                self.current_object_held = current_sprite    
            else:
                self.current_object_held = current_sprite    
                
            

        # Move Object
        if mouse_down[0] and self.current_object_held != None:
            self.current_object_held.rect.x = mouse_pos[0]
            self.current_object_held.rect.y = mouse_pos[1]

        # Resize Object
        elif mouse_down[2] and self.current_object_held != None:
            size = (mouse_pos[0] - self.current_object_held.rect.x, mouse_pos[1] - self.current_object_held.rect.y)
            self.current_object_held.apply_new_size(size)

        # Inspect Object
        elif mouse_down[1] and self.current_object_held != None and self.ui_inspect_object == None:
            self.inspect_object = self.current_object_held

            self.ui_inspect_object = Button_Shape((15, 150), (75, 50), "Increment Inspect", (255, 0, 0), (0, 255, 0), self.increment_inspect_type)
            ui_manager.elements.append(self.ui_inspect_object)

        # If Inspecting Exit Early
        elif self.inspect_object != None:
            pass

        # If Nothing Leave
        else:
            self.current_object_held = None
            self.inspect_object = None

        
            

    def draw(self, surface):
        for obj in self.objects.sprites():
            surface.blit(obj.image, [obj.rect.x - self.camera_pos[0], obj.rect.y - self.camera_pos[1]])

        for ent in self.enemies.sprites():
            surface.blit(ent.image, [ent.rect.x - self.camera_pos[0], ent.rect.y - self.camera_pos[1]])


    def increment_inspect_type(self):
        if self.inspect_object:
            for i in self.sprite_container:
                if self.sprite_container[i] == self.inspect_object.name:
                    self.inspect_object.default_image = self.images[self.sprite_container[(i + 1) % len(self.sprite_container)]["name"]]
                    self.inspect_object.apply_new_size((self.inspect_object.rect.w, self.inspect_object.rect.h))
                



class SpriteObject(pygame.sprite.Sprite):
    def __init__(self, rect, img, name=""):
        super().__init__()
        self.rect = rect
        self.default_image = img
        self.image = img

        self.name = name

    def apply_new_size(self, size):
        size = (pygame.math.clamp(size[0], 1, 100000), pygame.math.clamp(size[1], 1, 100000))
        self.rect.w = size[0]
        self.rect.h = size[1]
        self.image = pygame.transform.scale(self.default_image, size)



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
        editor.objects.add(SpriteObject(pygame.Rect(mouse_pos[0] + editor.camera_pos[0], mouse_pos[1] + editor.camera_pos[1], img.get_width(), img.get_height()), img, editor.sprite_container[0]["name"]))
        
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
        editor.update(dt)


    screen.fill((255,255,255)) 

    if STATE.lower() == "menu":
        pass
    elif STATE.lower() == "edit":
        editor.draw(screen)

    ui_manager.draw(screen)
    pygame.display.flip()

pygame.quit()
