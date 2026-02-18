import pygame
import random
from settings import *

class Enemy:
    def __init__(self, speed=2):
        self.size = 35
        self.speed = speed

        # Spawn at random edge
        side = random.choice(["top", "bottom", "left", "right"])

        if side == "top":
            self.x = random.randint(0, WIDTH)
            self.y = 0
        elif side == "bottom":
            self.x = random.randint(0, WIDTH)
            self.y = HEIGHT
        elif side == "left":
            self.x = 0
            self.y = random.randint(0, HEIGHT)
        else:
            self.x = WIDTH
            self.y = random.randint(0, HEIGHT)

        self.rect = pygame.Rect(self.x, self.y, self.size, self.size)

    def update(self, player):
        dx = player.rect.centerx - self.rect.centerx
        dy = player.rect.centery - self.rect.centery
        distance = (dx**2 + dy**2) ** 0.5

        if distance != 0:
            dx /= distance
            dy /= distance

        self.rect.x += dx * self.speed
        self.rect.y += dy * self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, RED, self.rect)
