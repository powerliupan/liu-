import pygame
import random
import math
import time

# 初始化Pygame
pygame.init()

# 游戏常量
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# 颜色定义
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)


class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 40
        self.height = 30
        # 基础飞机图像（像素风格）
        self.base_image = pygame.Surface((self.width, self.height))
        self.base_image.fill(GREEN)
        # 添加一些细节
        pygame.draw.rect(self.base_image, (0, 100, 0), (10, 5, 20, 10))  # 机身
        pygame.draw.polygon(self.base_image, BLUE, [(0, 15), (10, 5), (10, 25)])  # 机头
        pygame.draw.polygon(self.base_image, BLUE, [(40, 15), (30, 5), (30, 25)])  # 机尾

        # 其他皮肤
        self.skins = []

        # 创建几种不同的皮肤
        skin1 = pygame.Surface((self.width, self.height))
        skin1.fill(RED)
        pygame.draw.rect(skin1, (100, 0, 0), (10, 5, 20, 10))
        pygame.draw.polygon(skin1, YELLOW, [(0, 15), (10, 5), (10, 25)])
        pygame.draw.polygon(skin1, YELLOW, [(40, 15), (30, 5), (30, 25)])
        self.skins.append(skin1)

        skin2 = pygame.Surface((self.width, self.height))
        skin2.fill(BLUE)
        pygame.draw.rect(skin2, (0, 0, 100), (10, 5, 20, 10))
        pygame.draw.circle(skin2, YELLOW, (20, 15), 8)
        self.skins.append(skin2)

        self.current_skin = 0
        self.image = self.base_image
        self.speed = 5

    def update(self, keys):
        if keys[pygame.K_LEFT] and self.x > 0:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] and self.x < SCREEN_WIDTH - self.width:
            self.x += self.speed

    def change_skin(self):
        self.current_skin = (self.current_skin + 1) % (len(self.skins) + 1)
        if self.current_skin == 0:
            self.image = self.base_image
        else:
            self.image = self.skins[self.current_skin - 1]

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))


class Bullet:
    def __init__(self, x, y, is_laser=False):
        self.x = x
        self.y = y
        self.width = 4 if not is_laser else 6
        self.height = 10 if not is_laser else 20
        self.speed = 7
        self.is_laser = is_laser
        self.color = YELLOW if not is_laser else RED

    def update(self):
        self.y -= self.speed
        return self.y < 0  # 返回是否超出屏幕

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)


class Enemy:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 30
        self.height = 30
        self.speed_x = random.choice([-2, -1, 1, 2])
        self.speed_y = random.choice([1, 2])
        self.image = pygame.Surface((self.width, self.height))
        self.image.fill(RED)
        pygame.draw.rect(self.image, (100, 0, 0), (5, 5, 20, 20))
        pygame.draw.circle(self.image, BLACK, (15, 10), 3)  # 眼睛
        pygame.draw.circle(self.image, BLACK, (25, 10), 3)  # 眼睛

    def update(self):
        self.x += self.speed_x
        self.y += self.speed_y

        # 边界反弹
        if self.x <= 0 or self.x >= SCREEN_WIDTH - self.width:
            self.speed_x = -self.speed_x
        if self.y <= 0 or self.y >= SCREEN_HEIGHT // 2 - self.height:
            self.speed_y = -self.speed_y

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("飞机大战")
        self.clock = pygame.time.Clock()

        self.player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50)
        self.bullets = []
        self.enemies = []

        self.score = 0
        self.font = pygame.font.Font(None, 36)

        self.laser_mode = False
        self.laser_end_time = 0
        self.enemy_spawn_timer = 0
        self.enemy_spawn_delay = 60  # 每秒生成一个敌人

        # 背景星星效果
        self.stars = [(random.randint(0, SCREEN_WIDTH), random.randint(0, SCREEN_HEIGHT // 2),
                       random.randint(1, 3)) for _ in range(100)]

    def spawn_enemy(self):
        x = random.randint(0, SCREEN_WIDTH - 30)
        y = random.randint(50, SCREEN_HEIGHT // 2 - 50)
        self.enemies.append(Enemy(x, y))

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    # 发射子弹
                    bullet_x = self.player.x + self.player.width // 2 - 2
                    bullet_y = self.player.y
                    self.bullets.append(Bullet(bullet_x, bullet_y, self.laser_mode))
                elif event.key == pygame.K_s:  # 按S键切换皮肤
                    self.player.change_skin()
        return True

    def update(self):
        keys = pygame.key.get_pressed()
        self.player.update(keys)

        # 更新子弹
        bullets_to_remove = []
        for i, bullet in enumerate(self.bullets):
            if bullet.update():
                bullets_to_remove.append(i)
        for i in reversed(bullets_to_remove):
            del self.bullets[i]

        # 更新敌人
        for enemy in self.enemies:
            enemy.update()

        # 检测碰撞
        bullets_to_remove = []
        enemies_to_remove = []
        for i, bullet in enumerate(self.bullets):
            for j, enemy in enumerate(self.enemies):
                if bullet.get_rect().colliderect(enemy.get_rect()):
                    if i not in bullets_to_remove and j not in enemies_to_remove:
                        bullets_to_remove.append(i)
                        enemies_to_remove.append(j)
                        self.score += 1

        # 删除被击中的敌人和子弹
        for i in reversed(bullets_to_remove):
            if i < len(self.bullets):
                del self.bullets[i]
        for i in reversed(enemies_to_remove):
            if i < len(self.enemies):
                del self.enemies[i]

        # 生成新敌人
        self.enemy_spawn_timer += 1
        if self.enemy_spawn_timer >= self.enemy_spawn_delay:
            self.spawn_enemy()
            self.enemy_spawn_timer = 0

        # 检查是否触发激光模式
        if self.score > 0 and self.score % 10 == 0 and not self.laser_mode:
            self.laser_mode = True
            self.laser_end_time = time.time() + 5  # 5秒后结束
        elif self.laser_mode and time.time() >= self.laser_end_time:
            self.laser_mode = False

    def draw(self):
        # 绘制背景
        self.screen.fill(BLACK)

        # 绘制星星背景
        for x, y, size in self.stars:
            pygame.draw.circle(self.screen, WHITE, (x, y), size)

        # 绘制分隔线（下半部分和上半部分的分界）
        pygame.draw.line(self.screen, (50, 50, 50), (0, SCREEN_HEIGHT // 2), (SCREEN_WIDTH, SCREEN_HEIGHT // 2), 2)

        # 绘制游戏对象
        self.player.draw(self.screen)

        for bullet in self.bullets:
            bullet.draw(self.screen)

        for enemy in self.enemies:
            enemy.draw(self.screen)

        # 绘制UI
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))

        # 显示当前模式
        if self.laser_mode and time.time() < self.laser_end_time:
            mode_text = self.font.render("LASER MODE!", True, RED)
            remaining_time = max(0, int(self.laser_end_time - time.time()))
            time_text = self.font.render(f"{remaining_time}s", True, RED)
            self.screen.blit(mode_text, (SCREEN_WIDTH - 150, 10))
            self.screen.blit(time_text, (SCREEN_WIDTH - 50, 50))

        # 显示操作提示
        hint_font = pygame.font.Font(None, 24)
        hint_text = hint_font.render("SPACE: Shoot | S: Change Skin", True, WHITE)
        self.screen.blit(hint_text, (10, SCREEN_HEIGHT - 30))

        pygame.display.flip()

    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()