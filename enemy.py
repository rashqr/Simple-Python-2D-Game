# Copyright (c) 2026 rashqr
# Licensed under the MIT License. See LICENSE in the project root.

import os
import pygame


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, folder, prefix, count, scale=3, ani=8):
        pygame.sprite.Sprite.__init__(self)
        self.images = []
        self.frame = 0
        self.ani = ani

        for i in range(1, count + 1):
            img = pygame.image.load(
                os.path.join("images", folder, f"{prefix}{i}.png")
            ).convert_alpha()
            img = pygame.transform.scale(
                img, (img.get_width() * scale, img.get_height() * scale)
            )
            self.images.append(img)

        self.image = self.images[0]
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.bottom = y

    def update(self):
        self.frame += 1
        if self.frame >= len(self.images) * self.ani:
            self.frame = 0
        self.image = self.images[self.frame // self.ani]
