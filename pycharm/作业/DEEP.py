import pygame
import sys
import random
import os

# 初始化 Pygame
pygame.init()

# 屏幕设置
WIDTH, HEIGHT = 800, 600
MID_Y = HEIGHT // 2
FPS = 60

# 颜色定义
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
ORANGE = (255, 165, 0)

# 创建窗口
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("像素飞机大战")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# -------------------- 加载背景图片 --------------------
background = None
if os.path.exists("background.png"):
    try:
        bg_img = pygame.image.load("background.png").convert()
        background = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))
    except:
        pass  # 加载失败则使用黑色背景

# -------------------- 飞机类 --------------------
class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(0, 0, 40, 40)
        self.rect.midbottom = (x, y)
        self.speed = 6
        self.image = None
        self.style_index = 0
        self.styles = []
        self._init_styles()

    def _init_styles(self):
        self.styles.append(self._draw_pixel_ship(BLUE, WHITE))
        img1 = self._load_image("ship1.png")
        if img1:
            self.styles.append(img1)
        else:
            self.styles.append(self._draw_pixel_ship(RED, WHITE))
        img2 = self._load_image("ship2.png")
        if img2:
            self.styles.append(img2)
        else:
            self.styles.append(self._draw_pixel_ship(GREEN, YELLOW))

    def _load_image(self, filename):
        if os.path.exists(filename):
            try:
                img = pygame.image.load(filename).convert_alpha()
                img = pygame.transform.scale(img, (40, 40))
                return img
            except:
                return None
        return None

    def _draw_pixel_ship(self, body_color, accent_color):
        surf = pygame.Surface((40, 40), pygame.SRCALPHA)
        pygame.draw.rect(surf, body_color, (18, 8, 4, 24))
        pygame.draw.rect(surf, body_color, (6, 22, 28, 6))
        pygame.draw.rect(surf, body_color, (10, 12, 20, 4))
        pygame.draw.rect(surf, accent_color, (17, 10, 6, 6))
        pygame.draw.rect(surf, accent_color, (16, 30, 8, 4))
        return surf

    def change_style(self):
        self.style_index = (self.style_index + 1) % len(self.styles)
        self.image = self.styles[self.style_index]
        self.rect.size = self.image.get_size()

    def set_style(self, index):
        if 0 <= index < len(self.styles):
            self.style_index = index
            self.image = self.styles[self.style_index]

    def update(self, keys):
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > WIDTH:
            self.rect.right = WIDTH

    def draw(self, surface):
        surface.blit(self.image, self.rect)

# -------------------- 小怪类 --------------------
class Enemy:
    def __init__(self):
        self.size = 32
        self.rect = pygame.Rect(0, 0, self.size, self.size)
        self.rect.x = random.randint(0, WIDTH - self.size)
        self.rect.y = random.randint(0, MID_Y - self.size)
        self.speed_x = random.choice([-3, -2, -1, 1, 2, 3])
        self.speed_y = random.choice([-3, -2, -1, 1, 2, 3])
        self.color = random.choice([RED, ORANGE, (200, 0, 200), (255, 100, 100)])
        self.image = self._create_enemy_image()

    def _create_enemy_image(self):
        surf = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        pygame.draw.rect(surf, self.color, (4, 4, 24, 24))
        pygame.draw.rect(surf, WHITE, (8, 10, 6, 6))
        pygame.draw.rect(surf, WHITE, (18, 10, 6, 6))
        pygame.draw.rect(surf, BLACK, (10, 12, 2, 2))
        pygame.draw.rect(surf, BLACK, (20, 12, 2, 2))
        pygame.draw.rect(surf, BLACK, (10, 20, 12, 3))
        return surf

    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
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

# -------------------- 子弹类 --------------------
class Bullet:
    def __init__(self, x, y):
        self.rect = pygame.Rect(0, 0, 6, 10)
        self.rect.midbottom = (x, y)
        self.speed = -8
        self.color = YELLOW

    def update(self):
        self.rect.y += self.speed

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)

# -------------------- 游戏主函数 --------------------
def main():
    player = Player(WIDTH // 2, HEIGHT - 80)
    player.set_style(0)

    enemies = []
    bullets = []
    score = 0
    last_score = 0

    shoot_timer = 0
    shoot_delay = 20

    laser_active = False
    laser_duration = 5 * FPS
    laser_timer = 0

    spawn_timer = 0
    spawn_delay = 60

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:
                    player.change_style()

        keys = pygame.key.get_pressed()
        player.update(keys)

        if not laser_active:
            shoot_timer += 1
            if shoot_timer >= shoot_delay:
                shoot_timer = 0
                bullet = Bullet(player.rect.midtop[0], player.rect.midtop[1])
                bullets.append(bullet)

        spawn_timer += 1
        if spawn_timer >= spawn_delay:
            spawn_timer = 0
            enemies.append(Enemy())

        for bullet in bullets[:]:
            bullet.update()
            if bullet.rect.bottom < 0:
                bullets.remove(bullet)
                continue
            hit_enemy = None
            for enemy in enemies:
                if bullet.rect.colliderect(enemy.rect):
                    hit_enemy = enemy
                    break
            if hit_enemy:
                bullets.remove(bullet)
                enemies.remove(hit_enemy)
                score += 1

        for enemy in enemies:
            enemy.update()

        if score > 0 and score % 10 == 0 and score // 10 > last_score // 10 and not laser_active:
            laser_active = True
            laser_timer = laser_duration
        last_score = score

        if laser_active:
            laser_timer -= 1
            laser_x = player.rect.centerx
            laser_rect = pygame.Rect(laser_x - 3, 0, 6, player.rect.top)
            for enemy in enemies[:]:
                if laser_rect.colliderect(enemy.rect):
                    enemies.remove(enemy)
                    score += 1
            if laser_timer <= 0:
                laser_active = False

        # ----- 绘制背景（图片或黑色）-----
        if background:
            screen.blit(background, (0, 0))
        else:
            screen.fill(BLACK)

        # 可选：绘制半透明中线（可根据背景决定是否保留）
        pygame.draw.line(screen, (50, 50, 50), (0, MID_Y), (WIDTH, MID_Y), 1)

        for enemy in enemies:
            enemy.draw(screen)
        for bullet in bullets:
            bullet.draw(screen)

        if laser_active:
            laser_x = player.rect.centerx
            laser_surface = pygame.Surface((10, player.rect.top), pygame.SRCALPHA)
            laser_surface.fill((255, 0, 100, 120))
            screen.blit(laser_surface, (laser_x - 5, 0))
            pygame.draw.line(screen, (255, 100, 100), (laser_x, 0), (laser_x, player.rect.top), 2)

        player.draw(screen)

        score_text = font.render(f"击杀: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        if laser_active:
            sec_left = max(0, laser_timer // FPS + 1)
            laser_text = font.render(f"激光 {sec_left}s", True, CYAN)
            screen.blit(laser_text, (10, 50))

        style_hint = font.render("按C换样式", True, (150, 150, 150))
        screen.blit(style_hint, (WIDTH - 150, 10))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()