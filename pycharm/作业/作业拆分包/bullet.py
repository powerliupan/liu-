import pygame
from settings import *

class Bullet:
    def __init__(self, x, y):
        self.rect = pygame.Rect(0, 0, BULLET_WIDTH, BULLET_HEIGHT)
        self.rect.midbottom = (x, y)
        self.speed = BULLET_SPEED
        self.color = YELLOW

    def update(self):
        self.rect.y += self.speed

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)

def draw_laser(surface, laser_x, top_y, alpha=120):
    """绘制激光特效"""
    # 半透明宽光束
    laser_surf = pygame.Surface((LASER_WIDTH, top_y), pygame.SRCALPHA)
    laser_surf.fill((255, 0, 100, alpha))
    surface.blit(laser_surf, (laser_x - LASER_WIDTH//2, 0))
    # 中心亮线
    pygame.draw.line(surface, (255, 100, 100),
                     (laser_x, 0), (laser_x, top_y), 2)