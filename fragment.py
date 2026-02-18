import pygame
import random

class Fragment:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = random.randint(4, 8)
        self.dx = random.uniform(-4, 4)
        self.dy = random.uniform(-4, 4)
        self.life = 30  # frames

    def update(self):
        self.x += self.dx
        self.y += self.dy
        self.life -= 1

    def draw(self, screen):
        pygame.draw.rect(screen, (0, 255, 120),
                         (self.x, self.y, self.size, self.size))
