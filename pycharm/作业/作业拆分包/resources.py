import pygame
import os
from settings import *

def load_image(path, size=None):
    """加载图片，可选缩放，失败返回None"""
    if not os.path.exists(path):
        return None
    try:
        img = pygame.image.load(path).convert_alpha()
        if size:
            img = pygame.transform.scale(img, size)
        return img
    except:
        return None

def get_background():
    """返回背景图，若不存在则返回None"""
    return load_image("background.png", (WIDTH, HEIGHT))

def get_ship_image():
    """返回玩家飞机图片，加载失败则用像素绘制兜底"""
    img = load_image("my_ship.png", (PLAYER_SIZE, PLAYER_SIZE))
    if img:
        return img
    # 兜底：代码绘制一个简单的蓝色飞机
    surf = pygame.Surface((PLAYER_SIZE, PLAYER_SIZE), pygame.SRCALPHA)
    pygame.draw.rect(surf, BLUE, (18, 8, 4, 24))
    pygame.draw.rect(surf, BLUE, (6, 22, 28, 6))
    pygame.draw.rect(surf, BLUE, (10, 12, 20, 4))
    pygame.draw.rect(surf, WHITE, (17, 10, 6, 6))
    pygame.draw.rect(surf, WHITE, (16, 30, 8, 4))
    return surf
