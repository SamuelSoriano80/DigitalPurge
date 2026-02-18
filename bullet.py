import pygame
from settings import *

class Bullet:
    def __init__(self, x, y, target_x, target_y):
        self.radius = 6
        self.speed = 10
        self.x = x
        self.y = y

        # Calculate direction vector
        dx = target_x - x
        dy = target_y - y
        distance = (dx**2 + dy**2) ** 0.5

        # Normalize direction
        self.dx = dx / distance
        self.dy = dy / distance

    def update(self):
        self.x += self.dx * self.speed
        self.y += self.dy * self.speed

    def draw(self, screen):
        pygame.draw.circle(screen, BLUE, (int(self.x), int(self.y)), self.radius)

    def is_off_screen(self):
        return (
            self.x < 0 or
            self.x > WIDTH or
            self.y < 0 or
            self.y > HEIGHT
        )
    
    def get_rect(self):
        return pygame.Rect(
            self.x - self.radius,
            self.y - self.radius,
            self.radius * 2,
            self.radius * 2
        )
