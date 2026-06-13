import pygame
from settings import *
from player import Player
from enemy import Enemy
from bullet import Bullet, draw_laser
from resources import get_background, get_ship_image

class GameState:
    def __init__(self):
        # 加载背景和飞机图片
        self.background = get_background()
        ship_image = get_ship_image()
        self.player = Player(WIDTH // 2, HEIGHT - 80, ship_image)
        self.enemies = []
        self.bullets = []
        self.score = 0
        self.last_score = 0

        # 射击计时
        self.shoot_timer = 0

        # 激光状态
        self.laser_active = False
        self.laser_timer = 0

        # 敌人生成计时
        self.spawn_timer = 0

    def update(self, keys):
        """每一帧调用，更新所有对象状态"""
        # 玩家移动
        self.player.update(keys)

        # 自动射击（激光状态下不发射）
        if not self.laser_active:
            self.shoot_timer += 1
            if self.shoot_timer >= SHOOT_DELAY:
                self.shoot_timer = 0
                bullet = Bullet(self.player.rect.midtop[0],
                                self.player.rect.midtop[1])
                self.bullets.append(bullet)

        # 敌人生成
        self.spawn_timer += 1
        if self.spawn_timer >= ENEMY_SPAWN_DELAY:
            self.spawn_timer = 0
            self.enemies.append(Enemy())

        # 子弹更新与碰撞
        for bullet in self.bullets[:]:
            bullet.update()
            if bullet.rect.bottom < 0:
                self.bullets.remove(bullet)
                continue
            # 检测碰撞
            hit = None
            for enemy in self.enemies:
                if bullet.rect.colliderect(enemy.rect):
                    hit = enemy
                    break
            if hit:
                self.bullets.remove(bullet)
                self.enemies.remove(hit)
                self.score += 1

        # 敌人移动
        for enemy in self.enemies:
            enemy.update()

        # 激光触发与结束
        if self.score > 0 and self.score % 10 == 0 and \
           self.score // 10 > self.last_score // 10 and not self.laser_active:
            self.laser_active = True
            self.laser_timer = LASER_DURATION
        self.last_score = self.score

        if self.laser_active:
            self.laser_timer -= 1
            # 激光碰撞检测
            laser_x = self.player.rect.centerx
            laser_rect = pygame.Rect(laser_x - 3, 0, 6, self.player.rect.top)
            for enemy in self.enemies[:]:
                if laser_rect.colliderect(enemy.rect):
                    self.enemies.remove(enemy)
                    self.score += 1
            if self.laser_timer <= 0:
                self.laser_active = False

    def draw(self, screen):
        """绘制所有对象与UI"""
        # 背景
        if self.background:
            screen.blit(self.background, (0, 0))
        else:
            screen.fill(BLACK)

        # 游戏对象
        for enemy in self.enemies:
            enemy.draw(screen)
        for bullet in self.bullets:
            bullet.draw(screen)

        # 激光效果
        if self.laser_active:
            draw_laser(screen, self.player.rect.centerx, self.player.rect.top)

        # 玩家
        self.player.draw(screen)

        # UI文字
        score_text = FONT.render(f"score: {self.score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        if self.laser_active:
            sec_left = max(0, self.laser_timer // FPS + 1)
            laser_text = FONT.render(f"laser: {sec_left}s", True, CYAN)
            screen.blit(laser_text, (10, 50))


