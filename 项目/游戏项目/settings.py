# 屏幕
WIDTH, HEIGHT = 800, 600
MID_Y = HEIGHT // 2
FPS = 60

# 玩家
PLAYER_SPEED = 6
PLAYER_SIZE = 80

# 射击
SHOOT_DELAY = 10        # 帧数间隔
BULLET_WIDTH = 6
BULLET_HEIGHT = 10
BULLET_SPEED = -8

#
ENEMY_SIZE = 32
ENEMY_SPEED_RANGE = [-3, -2, -1, 1, 2, 3]
ENEMY_SPAWN_DELAY = 60   # 帧

# 激光
LASER_DURATION = 5 * FPS  # 5秒（帧数）
LASER_WIDTH = 10

# 颜色
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
ORANGE = (255, 165, 0)
PURPLE = (200, 0, 200)
PINK = (255, 100, 100)

# UI 字体
import pygame
pygame.init()
FONT = pygame.font.Font(None, 36)