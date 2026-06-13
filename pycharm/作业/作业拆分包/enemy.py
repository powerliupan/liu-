import pygame
import random
from settings import *

class Enemy:
    def __init__(self):
        self.size = ENEMY_SIZE
        self.rect = pygame.Rect(0, 0, self.size, self.size)
        self.rect.x = random.randint(0, WIDTH - self.size)
        self.rect.y = random.randint(0, MID_Y - self.size)
        self.speed_x = random.choice(ENEMY_SPEED_RANGE)
        self.speed_y = random.choice(ENEMY_SPEED_RANGE)
        self.color = random.choice([RED, ORANGE, PURPLE, PINK])
        self.image = self._create_image()

    def _create_image(self):
        surf = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        # 身体
        pygame.draw.rect(surf, self.color, (4, 4, 24, 24))
        # 白眼
        pygame.draw.rect(surf, WHITE, (8, 10, 6, 6))
        pygame.draw.rect(surf, WHITE, (18, 10, 6, 6))
        # 黑瞳孔
        pygame.draw.rect(surf, BLACK, (10, 12, 2, 2))
        pygame.draw.rect(surf, BLACK, (20, 12, 2, 2))
        # 嘴
        pygame.draw.rect(surf, BLACK, (10, 20, 12, 3))
        return surf

    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        # 边界反弹并修正
        if self.rect.left < 0 or self.rect.right > WIDTH:
            self.speed_x *= -1
            self.rect.x = max(0, min(WIDTH - self.size, self.rect.x))
        if self.rect.top < 0:
            self.speed_y *= -1
            self.rect.top = 0
        if self.rect.bottom > MID_Y:
            self.speed_y *= -1
            self.rect.bottom = MID_Y

    def draw(self, surface):
        surface.blit(self.image, self.rect)