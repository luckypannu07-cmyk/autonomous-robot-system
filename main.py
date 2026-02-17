import pygame
from environment import Environment
from mapping import OccupancyGrid
from robot import Robot

pygame.init()

WIDTH, HEIGHT = 900, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Company-Level Multi-Robot Autonomous System")

clock = pygame.time.Clock()

environment = Environment()
mapping = OccupancyGrid()

robots = [
    Robot(200,200,(0,255,0)),
    Robot(400,300,(255,255,0)),
    Robot(600,400,(0,200,255))
]

for r in robots:
    r.plan(mapping)

running = True
while running:
    clock.tick(60)
    screen.fill((20,20,25))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    environment.draw(screen)

    for r in robots:
        r.lidar(screen, environment, mapping)
        r.move(robots, mapping, environment) 
        r.draw(screen)

    pygame.display.update()

pygame.quit()
