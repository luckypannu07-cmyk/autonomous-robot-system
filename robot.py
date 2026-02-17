import pygame
import math
import random
from planner import astar
from mapping import GRID_SIZE
from logger import RobotLogger


class Robot:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.radius = 8
        self.logger = RobotLogger()
        self.robot_id = id(self)
        self.color = color
        self.goal = (random.randint(0,30), random.randint(0,40))
        self.path = []

    def lidar(self, screen, environment, mapping):
        for angle in range(0, 360, 20):
            rad = math.radians(angle)
            for r in range(0, 70, 4):
                scan_x = self.x + r * math.cos(rad)
                scan_y = self.y + r * math.sin(rad)

                if scan_x < 0 or scan_x >= 900 or scan_y < 0 or scan_y >= 650:
                    break

                point = pygame.Rect(scan_x, scan_y, 2,2)

                for obs in environment.obstacles:
                    if obs.colliderect(point):
                        mapping.mark_obstacle(scan_x, scan_y)
                        break

                pygame.draw.line(screen, (80,160,220),
                                 (self.x, self.y),
                                 (scan_x, scan_y), 1)

    def plan(self, mapping):
        start = mapping.world_to_grid(self.x, self.y)
        self.path = astar(start, self.goal, mapping.grid)

    def move(self, robots, mapping, environment):

        if not self.path:
            self.plan(mapping)

            # If still no path after planning → assign new random goal
            if not self.path:
                self.goal = (
                    random.randint(0, mapping.grid.__len__() - 1),
                    random.randint(0, mapping.grid[0].__len__() - 1)
                )

        if self.path:
            next_cell = self.path[0]
            target_x = next_cell[1] * GRID_SIZE + GRID_SIZE//2
            target_y = next_cell[0] * GRID_SIZE + GRID_SIZE//2

            dx = target_x - self.x
            dy = target_y - self.y
            dist = math.hypot(dx, dy)

            if dist > 1:
                new_x = self.x + dx/dist
                new_y = self.y + dy/dist

                # Collision prediction
                future_rect = pygame.Rect(
                    new_x - self.radius,
                    new_y - self.radius,
                    self.radius*2,
                    self.radius*2
                )

                collision = False
                for obs in environment.obstacles:
                    if future_rect.colliderect(obs):
                        collision = True
                        break

                if not collision:
                    self.x = new_x
                    self.y = new_y
                else:
                    self.goal = (
                         random.randint(0, mapping.grid.__len__() - 1),
                         random.randint(0, mapping.grid[0].__len__() - 1)
                 )
                    self.plan(mapping)


            else:
                self.path.pop(0)

        # Inter-robot collision avoidance
        for other in robots:
            if other != self:
                if math.hypot(self.x - other.x, self.y - other.y) < 20:
                    self.x += random.uniform(-5, 5)
                    self.y += random.uniform(-5, 5)

        # Logging
        self.logger.log(self.robot_id, self.x, self.y, self.goal)


    def draw(self, screen):
        pygame.draw.circle(screen, self.color,
                           (int(self.x), int(self.y)), self.radius)
