"""
    Owen Evoy-Fuller,
    Elijah Persaud,
    Eliza Hasnat

    2026-11-02
    Final Project
"""

import pygame

from src.entity import EntityManager, Player # Elijah
from src.map import Map, MapObject # Owen

from src import settings as s # Eliza

pygame.init()

PIXEL_ART_SCALE = 2

class Game: 
    def __init__(self):
        self.size=(800,600)
        self.surface = pygame.display.set_mode(self.size)

        self.screen = pygame.surface.Surface([self.size[0]//PIXEL_ART_SCALE, self.size[1]//PIXEL_ART_SCALE])
        pygame.display.set_caption("Elijah Poster")

        self.font = pygame.Font()
        self.clock = pygame.time.Clock()
        self.fps = 60
        self.running = True


        self.game_lost = False

        self.camera_x = 0
        self.player = Player(50, 50, 24, 48, pygame.image.load("assets/images/player.png"))

        self.entity_manager = EntityManager()
        self.entity_manager.entity_group.add(self.player)

        self.map = Map()

        self.font = pygame.Font()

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


    def update(self, dt):

        # Player has died
        if self.player.health <= 0:
            # Tells the other parts of the class/program the game has ended
            self.game_lost = True

            # Continues to update the map objects
            self.map.update(self.camera_x, dt)

            
            for button in pygame.mouse.get_pressed():
                if button: pygame.event.post(pygame.Event(pygame.QUIT))

            return
        else:
            # Changes the camera destination
            self.camera_x = pygame.math.clamp(pygame.math.lerp(self.camera_x + self.player.vel[0] / 10, self.player.rect.x, s.CAMERA_LERP_SPEED), self.player.rect.x - (self.size[0]//PIXEL_ART_SCALE/2) - 50, self.player.rect.x - self.size[0]//PIXEL_ART_SCALE/2 + 50)

        # Updates the map objects
        self.map.update(self.camera_x, dt)

        # Updates the entity/sprite objects
        self.entity_manager.update(self.map.objects, dt)

        if self.player.rect.y > self.size[1] // PIXEL_ART_SCALE:
            # Make the player velocity upwards, to push the character from the oppsoite direction of the ground
            self.player.vel[1] = -s.JUMP_SPEED * 1.75
            self.player.health -= s.PLAYER_DAMAGE_BY_FALLING


    def draw(self):
        self.screen.fill((255,255,255))
        self.map.draw(self.screen, self.camera_x)
        self.entity_manager.draw(self.screen, self.camera_x)


        self.surface.blit(pygame.transform.scale(self.screen, self.surface.get_size()), [0, 0])

        if not self.game_lost:
            health_text = self.font.render("Health: " + str(self.player.health), True, (0, 0, 0))
            distance_text = self.font.render("Distance: " + str(self.player.rect.x * s.PIXELS_PER_METER) + "m", True, (0, 0, 0))
            player_speed_text = self.font.render("Speed: " + str(int(self.player.vel[0] * s.PIXELS_PER_METER)) + "m/s", True, (0, 0, 0))
            player_max_speed_text = self.font.render("Max Speed: " + str(int(self.player.max_speed * s.PIXELS_PER_METER)) + "m/s", True, (0, 0, 0))
            self.surface.blit(health_text, [15, 25])
            self.surface.blit(distance_text, [15, 50])
            self.surface.blit(player_speed_text, [15, 75])
            self.surface.blit(player_max_speed_text, [15, 100])
        else:
            grey_background = pygame.Surface(self.size, pygame.SRCALPHA)
            grey_background.convert_alpha()
            grey_background.fill((0, 0, 0, 200))
            self.surface.blit(grey_background, [0, 0])

            high_score = self.player.rect.x * s.PIXELS_PER_METER
            high_score_text = self.font.render("High Score: " + str(high_score) + "m", True, (255, 255, 255))
            
            condition_text = self.font.render("You Lost" if high_score < 5000 else "You Won!", True, (255, 255, 255))
            continue_text = self.font.render("To Continue Press Any Mouse Button", True, (255, 255, 255))

            self.surface.blit(condition_text, [200, 200])
            self.surface.blit(high_score_text, [200, 250])
            self.surface.blit(continue_text, [200, 300])

        pygame.display.flip()


game = Game()
game.run()
del game

pygame.quit()