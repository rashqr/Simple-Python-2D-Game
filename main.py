# Copyright (c) 2026 rashqr
# Licensed under the MIT License. See LICENSE in the project root.

# LIBRARIES
import pygame
import sys
import os

# VARIABLES
worldx = 960
worldy = 720
fps = 60
ani = 4
main = True


# OBJECTS


# SETTING
clock = pygame.time.Clock()
pygame.init()
world = pygame.display.set_mode([worldx, worldy])
backdrop = pygame.image.load(os.path.join("images", "stage.jpeg")).convert()
backdrop = pygame.transform.smoothscale(backdrop, (worldx, worldy))
backdropbox = world.get_rect()


# MAIN LOOP
while main:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            try:
                sys.exit()
            finally:
                main = False

        if event.type == pygame.KEYDOWN:
            if event.key == ord("q"):
                pygame.quit()
                try:
                    sys.exit()
                finally:
                    main = False

    world.blit(backdrop, backdropbox)

    pygame.display.flip()
    clock.tick(fps)
