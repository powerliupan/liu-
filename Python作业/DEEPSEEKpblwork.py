import pygame
import sys
import random
import os

# 初始化 Pygame
pygame.init()

# 屏幕设置（像素风格通过方块绘制实现）
WIDTH, HEIGHT = 800, 600
MID_Y = HEIGHT // 2  # 屏幕中线，小怪活动上限
FPS = 60

# 颜色定义（像素艺术常用纯色）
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

# 字体（使用像素字体感觉更好，这里用系统默认粗体）
font = pygame.font.Font(None, 36)

# -------------------- 飞机类 --------------------
class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(0, 0, 40, 40)  # 基础矩形
        self.rect.midbottom = (x, y)
        self.speed = 6
        self.image = None
        self.style_index = 0
        self.styles = []  # 存放不同样式表面

        # 准备样式列表：0-默认绘制，1/2-尝试加载图片
        self._init_styles()

    def _init_styles(self):
        # 样式0：像素绘制飞机（蓝白色）
        self.styles.append(self._draw_pixel_ship(BLUE, WHITE))
        # 样式1：尝试加载 ship1.png
        img1 = self._load_image("ship1.png")
        if img1:
            self.styles.append(img1)
        else:
            self.styles.append(self._draw_pixel_ship(RED, WHITE))  # 加载失败则红色默认
        # 样式2：尝试加载 ship2.png
        img2 = self._load_image("ship2.png")
        if img2:
            self.styles.append(img2)
        else:
            self.styles.append(self._draw_pixel_ship(GREEN, YELLOW))  # 加载失败则绿色默认

    def _load_image(self, filename):
        """尝试加载图片，若存在则返回缩放后的表面，否则返回None"""
        if os.path.exists(filename):
            try:
                img = pygame.image.load(filename).convert_alpha()
                # 缩放到适合飞机大小（保持宽高比，不超过40x40）
                img = pygame.transform.scale(img, (40, 40))
                return img
            except:
                return None
        return None

    def _draw_pixel_ship(self, body_color, accent_color):
        """用矩形绘制一个像素风格的飞机"""
        surf = pygame.Surface((40, 40), pygame.SRCALPHA)
        # 机身（中间竖条）
        pygame.draw.rect(surf, body_color, (18, 8, 4, 24))
        # 机翼
        pygame.draw.rect(surf, body_color, (6, 22, 28, 6))
        # 尾翼
        pygame.draw.rect(surf, body_color, (10, 12, 20, 4))
        # 驾驶舱（亮点）
        pygame.draw.rect(surf, accent_color, (17, 10, 6, 6))
        # 引擎喷口（亮点）
        pygame.draw.rect(surf, accent_color, (16, 30, 8, 4))
        return surf

    def change_style(self):
        """切换到下一个样式"""
        self.style_index = (self.style_index + 1) % len(self.styles)
        self.image = self.styles[self.style_index]
        # 更新矩形大小以匹配新图像（若加载图片可能尺寸不同，这里统一40x40）
        self.rect.size = self.image.get_size()

    def set_style(self, index):
        if 0 <= index < len(self.styles):
            self.style_index = index
            self.image = self.styles[self.style_index]

    def update(self, keys):
        # 左右移动
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
        # 边界限制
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
        # 随机初始位置（上半屏范围内）
        self.rect.x = random.randint(0, WIDTH - self.size)
        self.rect.y = random.randint(0, MID_Y - self.size)
        # 随机速度（像素格移动较慢）
        self.speed_x = random.choice([-3, -2, -1, 1, 2, 3])
        self.speed_y = random.choice([-3, -2, -1, 1, 2, 3])
        # 像素外观（随机颜色的小怪物）
        self.color = random.choice([RED, ORANGE, (200, 0, 200), (255, 100, 100)])
        self.image = self._create_enemy_image()

    def _create_enemy_image(self):
        surf = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        # 身体
        pygame.draw.rect(surf, self.color, (4, 4, 24, 24))
        # 眼睛（白色）
        pygame.draw.rect(surf, WHITE, (8, 10, 6, 6))
        pygame.draw.rect(surf, WHITE, (18, 10, 6, 6))
        # 瞳孔（黑色）
        pygame.draw.rect(surf, BLACK, (10, 12, 2, 2))
        pygame.draw.rect(surf, BLACK, (20, 12, 2, 2))
        # 嘴
        pygame.draw.rect(surf, BLACK, (10, 20, 12, 3))
        return surf

    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        # 左右边界反弹
        if self.rect.left < 0 or self.rect.right > WIDTH:
            self.speed_x *= -1
            self.rect.x = max(0, min(WIDTH - self.size, self.rect.x))
        # 上边界反弹
        if self.rect.top < 0:
            self.speed_y *= -1
            self.rect.top = 0
        # 下边界严格限制：不可越过中线，反弹并修正位置
        if self.rect.bottom > MID_Y:
            self.speed_y *= -1
            self.rect.bottom = MID_Y

    def draw(self, surface):
        surface.blit(self.image, self.rect)

# -------------------- 子弹类 --------------------
class Bullet:
    def __init__(self, x, y):
        self.rect = pygame.Rect(0, 0, 6, 10)  # 点状子弹大小
        self.rect.midbottom = (x, y)  # 从飞机顶部发出
        self.speed = -8  # 向上移动
        self.color = YELLOW

    def update(self):
        self.rect.y += self.speed

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)

# -------------------- 游戏主函数 --------------------
def main():
    # 初始化对象
    player = Player(WIDTH // 2, HEIGHT - 80)
    player.set_style(0)  # 默认样式

    enemies = []
    bullets = []
    score = 0
    last_score = 0  # 用于检测10的倍数触发

    # 自动射击计时器
    shoot_timer = 0
    shoot_delay = 20  # 帧数间隔（20帧≈0.33秒一次）

    # 激光状态
    laser_active = False
    laser_duration = 5 * FPS  # 5秒的帧数
    laser_timer = 0

    # 敌人生成计时器
    spawn_timer = 0
    spawn_delay = 60  # 每1秒生成一只（60帧）

    running = True
    while running:
        # ----- 事件处理 -----
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:
                    # 按 C 键切换飞机样式
                    player.change_style()

        # ----- 键盘状态 -----
        keys = pygame.key.get_pressed()

        # ----- 更新玩家 -----
        player.update(keys)

        # ----- 自动射击（激光激活时不发射普通子弹）-----
        if not laser_active:
            shoot_timer += 1
            if shoot_timer >= shoot_delay:
                shoot_timer = 0
                # 从飞机顶部中央发射子弹
                bullet = Bullet(player.rect.midtop[0], player.rect.midtop[1])
                bullets.append(bullet)

        # ----- 生成敌人 -----
        spawn_timer += 1
        if spawn_timer >= spawn_delay:
            spawn_timer = 0
            enemies.append(Enemy())

        # ----- 更新子弹与碰撞（普通子弹）-----
        for bullet in bullets[:]:
            bullet.update()
            # 飞出屏幕移除
            if bullet.rect.bottom < 0:
                bullets.remove(bullet)
                continue
            # 碰撞检测：子弹 vs 敌人
            hit_enemy = None
            for enemy in enemies:
                if bullet.rect.colliderect(enemy.rect):
                    hit_enemy = enemy
                    break
            if hit_enemy:
                bullets.remove(bullet)
                enemies.remove(hit_enemy)
                score += 1

        # ----- 更新敌人移动 -----
        for enemy in enemies:
            enemy.update()

        # ----- 激光模式管理 -----
        # 检测是否刚达到10的倍数（且分数>0，避免开局触发）
        if score > 0 and score % 10 == 0 and score // 10 > last_score // 10 and not laser_active:
            laser_active = True
            laser_timer = laser_duration
        last_score = score

        if laser_active:
            laser_timer -= 1
            # 激光线范围：飞机顶部中央 x 坐标 ± 3 像素（激光宽度6）
            laser_x = player.rect.centerx
            laser_rect = pygame.Rect(laser_x - 3, 0, 6, player.rect.top)
            # 消灭激光路径上的所有小怪
            for enemy in enemies[:]:
                if laser_rect.colliderect(enemy.rect):
                    enemies.remove(enemy)
                    score += 1
            # 时间到，关闭激光
            if laser_timer <= 0:
                laser_active = False

        # ----- 绘制 -----
        screen.fill(BLACK)

        # 绘制中线参考（可选，半透明线表示上半区边界）
        pygame.draw.line(screen, (50, 50, 50), (0, MID_Y), (WIDTH, MID_Y), 1)

        # 绘制所有对象
        for enemy in enemies:
            enemy.draw(screen)
        for bullet in bullets:
            bullet.draw(screen)

        # 绘制激光效果
        if laser_active:
            laser_x = player.rect.centerx
            # 绘制一条较宽的半透明激光束
            laser_surface = pygame.Surface((10, player.rect.top), pygame.SRCALPHA)
            laser_surface.fill((255, 0, 100, 120))  # 红色半透明
            screen.blit(laser_surface, (laser_x - 5, 0))
            # 激光中心亮线
            pygame.draw.line(screen, (255, 100, 100), (laser_x, 0), (laser_x, player.rect.top), 2)

        # 绘制飞机
        player.draw(screen)

        # 左上角计数器
        score_text = font.render(f"击杀: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        # 若激光激活，显示倒计时
        if laser_active:
            sec_left = max(0, laser_timer // FPS + 1)
            laser_text = font.render(f"激光 {sec_left}s", True, CYAN)
            screen.blit(laser_text, (10, 50))

        # 提示切换样式
        style_hint = font.render("按C换样式", True, (150, 150, 150))
        screen.blit(style_hint, (WIDTH - 150, 10))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()