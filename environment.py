import pygame
import random

WIDTH, HEIGHT = 900, 650

class Environment:
    def __init__(self):
        self.obstacles = self.generate_obstacles()

    def generate_obstacles(self):
        obs = []
        for _ in range(15):
            obs.append(
                pygame.Rect(
                    random.randint(100, WIDTH-150),
                    random.randint(100, HEIGHT-150),
                    random.randint(40, 100),
                    random.randint(40, 100)
                )
            )
        return obs

    def draw(self, screen):
        for obstacle in self.obstacles:
            pygame.draw.rect(screen, (200,50,50), obstacle)
