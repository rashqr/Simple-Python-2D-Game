# Copyright (c) 2026 rashqr
# Licensed under the MIT License. See LICENSE in the project root.

import os
import pygame


class Player(pygame.sprite.Sprite):
    def __init__(self, ani=8, scale=3):
        pygame.sprite.Sprite.__init__(self)
        self.movex = 0
        self.movey = 0
        self.frame = 0
        self.ani = ani
        self.images = []
        self.facing_right = True

        for i in range(1, 5):
            img = pygame.image.load(
                os.path.join("images", "ginger", f"walk_{i}.png")
            ).convert_alpha()
            img = pygame.transform.scale(
                img, (img.get_width() * scale, img.get_height() * scale)
            )
            self.images.append(img)

        idle = pygame.image.load(
            os.path.join("images", "ginger", "idle.png")
        ).convert_alpha()
        self.idle_image = pygame.transform.scale(
            idle, (idle.get_width() * scale, idle.get_height() * scale)
        )

        self.image = self.idle_image
        self.rect = self.image.get_rect()

    def control(self, x, y):
        self.movex += x
        self.movey += y

    def update(self):
        self.rect.x = self.rect.x + self.movex
        self.rect.y = self.rect.y + self.movey
        # Right
        if self.movex > 0:
            self.facing_right = True
            self.frame += 1
            if self.frame >= len(self.images) * self.ani:
                self.frame = 0
            self.image = self.images[self.frame // self.ani]
        # Left
        elif self.movex < 0:
            self.facing_right = False
            self.frame += 1
            if self.frame >= len(self.images) * self.ani:
                self.frame = 0
            self.image = pygame.transform.flip(
                self.images[self.frame // self.ani], True, False
            )
        else:
            self.frame = 0
            if self.facing_right:
                self.image = self.idle_image
            else:
                self.image = pygame.transform.flip(self.idle_image, True, False)
