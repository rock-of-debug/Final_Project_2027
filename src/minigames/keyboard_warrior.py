import pygame, json

from src.minigame_framework.minigame_framework import Minigame

MusicPaths = [
    {
        "music":"assets/music/Juhani Junkala Level 1.wav", 
        "nodes": "assets/music/Juhani Junkala Level 1.json"
    }
]

class Node:
    speed = 1
    radius = 15

    def __init__(self, pos, color, scancode):
        self.pos = pos 
        self.color = color
        self.scancode = scancode

    def update(self, dt):
        self.pos[1] += Node.speed * dt



class KeyboardWarrior(Minigame):
    def __init__(self):
        super().__init__()

        self.active_nodes = []

        self.music_path = MusicPaths[0]["music"]
        with open(MusicPaths[0]["nodes"], "r") as f:
            nodesFile = json.load(f)
            self.node_list = nodesFile["Nodes"]

        self.started = False

    def update(self, dt):
        for node in self.active_nodes:
            node.update(dt)

    def draw(self, surface: pygame.Surface):
        for node in self.active_nodes:
            pygame.draw.circle(surface, node.color, node.pos, Node.radius)

    def event(self, event_data: pygame.event.Event):
        if event_data.type == pygame.KEYDOWN:
            if event_data.scancode == pygame.K_w:
                pass

    def open(self):
        """ Code executed upon the opening of this minigame. """
        self.started = True
        pygame.mixer_music.load(self.music_path)
        pygame.mixer_music.play()

        Node.radius = 20
        Node.speed = 15
        for i in range(5):
            self.active_nodes.append(Node([i*50+100, 25], [0,0,0], None))

    def close(self):
        """ Code executed upon the closing of this minigame. """
        self.started = False
