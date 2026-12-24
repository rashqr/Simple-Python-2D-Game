# Copyright (c) 2026 rashqr
# Licensed under the MIT License. See LICENSE in the project root.


# LIBRARIES
import pygame
import sys
import os
from player import Player
from enemy import Enemy

# VARIABLES
worldx = 960
worldy = 720
fps = 60
ani = 8
main = True


# SETTING
clock = pygame.time.Clock()
pygame.init()
world = pygame.display.set_mode([worldx, worldy])
backdrop = pygame.image.load(os.path.join("images", "stage_v2.jpeg")).convert()
backdrop = pygame.transform.smoothscale(backdrop, (worldx, worldy))
backdropbox = world.get_rect()
player = Player(ani=ani)
player.rect.x = 60
player.rect.bottom = 640
player_list = pygame.sprite.Group()
player_list.add(player)
steps = 2
enemy1 = Enemy(500, 613, os.path.join("slime", "Individual Sprites"), "slime", 4, ani=ani)

enemy_list = pygame.sprite.Group()
enemy_list.add(enemy1)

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
            if event.key == pygame.K_LEFT or event.key == ord("a"):
                player.control(-steps, 0)
            if event.key == pygame.K_RIGHT or event.key == ord("d"):
                player.control(steps, 0)
            if (
                event.key == pygame.K_UP
                or event.key == ord("w")
                or event.key == pygame.K_SPACE
            ):
                print("jump")

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == ord("a"):
                player.control(steps, 0)
            if event.key == pygame.K_RIGHT or event.key == ord("d"):
                player.control(-steps, 0)
            if event.key == ord("q"):
                pygame.quit()
                try:
                    sys.exit()
                finally:
                    main = False

    world.blit(backdrop, backdropbox)
    player.update()
    enemy_list.update()
    player_list.draw(world)
    enemy_list.draw(world)
    pygame.display.flip()
    clock.tick(fps)
