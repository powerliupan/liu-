"""
像素战机 Pixel Fighter
==================
操控: ← → / A D 移动  |  ESC 退出
自动射击  |  每 10 击杀触发 5 秒线状激光
替换战机图片: 将 ship.png 放在脚本同目录即可
替换怪物图片: enemy1.png / enemy2.png / enemy3.png

依赖: pip install pygame
"""
import pygame, random, sys, math, os

pygame.init()

# ===================== 常量 =====================
W, H = 480, 720
HALF_H = H // 2
FPS = 60

screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Pixel Fighter · 像素战机")
clock = pygame.time.Clock()

font_big = pygame.font.Font(None, 44)
font_sm = pygame.font.Font(None, 28)

WHITE = (255, 255, 255)
YELLOW = (255, 230, 80)
LASER_C = (0, 255, 200)
DIV_CLR = (30, 25, 50)

# ===================== 背景渐变 & 扫描线（预渲染） =====================
bg_surf = pygame.Surface((W, H))
for _y in range(H):
    pygame.draw.line(bg_surf,
        (int(10 + _y/H*5), int(8 + _y/H*3), int(22 + _y/H*10)),
        (0, _y), (W, _y))

scanlines = pygame.Surface((W, H), pygame.SRCALPHA)
for _y in range(0, H, 3):
    pygame.draw.line(scanlines, (0, 0, 0, 25), (0, _y), (W, _y))

# ===================== 精灵构建工具 =====================
def make_sprite(art, cmap, px=3):
    """将 ASCII 像素画转 Surface，'.' 为透明"""
    art = [r.ljust(max(len(s) for s in art), '.') for r in art]
    w, h = len(art[0]), len(art)
    sf = pygame.Surface((w * px, h * px), pygame.SRCALPHA)
    for y, row in enumerate(art):
        for x, ch in enumerate(row):
            if ch in cmap:
                pygame.draw.rect(sf, cmap[ch], (x*px, y*px, px, px))
    return sf

def load_sprite(path, art, cmap, px=3):
    """若存在外部图片则加载，否则用像素画生成"""
    if os.path.exists(path):
        return pygame.image.load(path).convert_alpha()
    return make_sprite(art, cmap, px)

# ===================== 战机精灵 =====================
# 替换方式：在脚本同目录放一张 ship.png 即可自动替换
SHIP_ART = [
    "......A......",
    ".....AAA.....",
    ".....ABA.....",
    "....AABAA....",
    "...AABBBAA...",
    "..CAABBBAAC..",
    ".CCAABBBAACC.",
    "CCAAABBBAAACC",
    ".CAABBBBBAAC.",
    "..C...A...C..",
    "......A......",
]
ship_img = load_sprite("ship.png", SHIP_ART,
    {'A': (70, 170, 255), 'B': (180, 235, 255), 'C': (35, 90, 200)})

# ===================== 怪物精灵 =====================
enemy_imgs = [
    # 怪物1 - 红色外星人
    load_sprite("enemy1.png", [
        ".R.......R.", "RR.......RR", "RR.RRRRR.RR", ".RRRYRYRRR.",
        "..RRYWYRR..", "..RRRRRRRR.", "...RRRRRR..", "..RR.RR.RR.",
        ".R...R...R.", "R.........R",
    ], {'R': (255,65,65), 'Y': (255,220,50), 'W': (255,255,255)}),
    # 怪物2 - 绿色史莱姆
    load_sprite("enemy2.png", [
        "....GG....", "...GGGG...", "..GGGGGG..", ".GGWGGWGG.",
        ".GGGGGGGG.", "GGGGGGGGGG", "GGDDDDDDGG", ".GG....GG.",
    ], {'G': (80,255,120), 'W': (255,255,255), 'D': (30,140,50)}),
    # 怪物3 - 紫色幽灵
    load_sprite("enemy3.png", [
        "...PPP...", "..PPPPP..", ".PPPPPPP.", ".PPWPPWP.",
        ".PPPPPPP.", "PPPPPPPPP", "PP.PPP.PP", "P...P...P",
    ], {'P': (180,60,220), 'W': (255,255,255)}),
]

# ===================== 游戏对象 =====================

class Star:
    """背景滚动星空"""
    def __init__(self):
        self.x, self.y = random.randint(0, W), random.randint(0, H)
        self.sp = random.uniform(0.3, 1.5)
        self.c = random.randint(20, 60)
        self.sz = 1 if self.sp < 0.8 else 2
    def update(self):
        self.y += self.sp
        if self.y > H:
            self.x, self.y = random.randint(0, W), -2
    def draw(self, s):
        v = self.c
        s.fill((v, v, v+10), (int(self.x), int(self.y), self.sz, self.sz))


class Player:
    """玩家战机"""
    def __init__(self):
        self.spr = ship_img
        self.rect = self.spr.get_rect(midbottom=(W // 2, H - 40))
        self.speed = 5
        self.cd = 0
        self.fire_rate = 10  # 射击冷却帧数

    def update(self, keys):
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
        self.rect.clamp_ip(screen.get_rect())
        if self.cd > 0:
            self.cd -= 1

    def shoot(self):
        if self.cd <= 0:
            self.cd = self.fire_rate
            return Bullet(self.rect.centerx, self.rect.top)
        return None

    def draw(self, s):
        s.blit(self.spr, self.rect)


class Bullet:
    """点状子弹"""
    SPEED = 9
    def __init__(self, x, y):
        self.x, self.y = float(x), float(y)
        self.alive = True
    def update(self):
        self.y -= self.SPEED
        if self.y < -10:
            self.alive = False
    def draw(self, s):
        pygame.draw.circle(s, YELLOW, (int(self.x), int(self.y)), 3)
        pygame.draw.circle(s, WHITE,  (int(self.x), int(self.y)), 1)


class Laser:
    """线状激光 —— 每 10 击杀触发，持续 5 秒"""
    DURATION = 5 * FPS
    def __init__(self, x):
        self.x = x
        self.remaining = self.DURATION
        self.active = True
        self.t = 0
    def update(self, ship_x):
        self.x = ship_x
        self.remaining -= 1
        self.t += 1
        if self.remaining <= 0:
            self.active = False
    def reset(self):
        self.remaining = self.DURATION
    def draw(self, s, y_end):
        if self.remaining < FPS and (self.remaining // 4) % 2 == 0:
            return
        pulse = (math.sin(self.t * 0.15) + 1) * 0.5
        for w, a in [(20, 20), (14, 40), (8, 80), (4, 160), (2, 240)]:
            alpha = int(a * (0.7 + 0.3 * pulse))
            layer = pygame.Surface((w, y_end), pygame.SRCALPHA)
            layer.fill((0, 255, 200, alpha))
            s.blit(layer, (self.x - w // 2, 0))


class Enemy:
    """小怪 —— 只在屏幕上半部分活动"""
    def __init__(self, spr):
        self.spr = spr
        self.rect = self.spr.get_rect()
        self.rect.x = random.randint(10, W - self.rect.width - 10)
        self.rect.bottom = random.randint(-100, -10)
        self.vx = random.choice([-1, 1]) * random.uniform(0.5, 2.0)
        self.vy = random.uniform(0.5, 1.8)
        self.alive = True
        self.t = random.uniform(0, 6.28)
        self.wave = random.choice([0, 1])  # 0=直线 1=正弦波

    def update(self):
        self.t += 0.05
        dx = self.vx + (math.sin(self.t) * 1.2 if self.wave else 0)
        self.rect.x += dx
        self.rect.y += self.vy
        # 左右反弹
        if self.rect.left < 0:
            self.rect.left = 0; self.vx = abs(self.vx)
        elif self.rect.right > W:
            self.rect.right = W; self.vx = -abs(self.vx)
        # 限制在上半部分
        if self.rect.bottom > HALF_H:
            self.rect.bottom = HALF_H; self.vy = -abs(self.vy)
        if self.rect.top < -150:
            self.vy = abs(self.vy)
    def draw(self, s):
        s.blit(self.spr, self.rect)


class Explosion:
    """像素爆炸粒子"""
    COLORS = [(255,100,40),(255,200,50),(255,255,120),(255,60,60),(255,160,30)]
    def __init__(self, x, y):
        self.ps = []
        for _ in range(16):
            a = random.uniform(0, math.tau)
            sp = random.uniform(1.5, 5.5)
            self.ps.append({
                'x': x, 'y': y,
                'vx': math.cos(a) * sp, 'vy': math.sin(a) * sp,
                'life': random.randint(12, 30), 'max': 30,
                'col': random.choice(self.COLORS), 'sz': random.randint(2, 6),
            })
    def update(self):
        for p in self.ps:
            p['x'] += p['vx']; p['y'] += p['vy']; p['vy'] += 0.08; p['life'] -= 1
        self.ps = [p for p in self.ps if p['life'] > 0]
    def draw(self, s):
        for p in self.ps:
            sz = max(1, int(p['sz'] * p['life'] / p['max']))
            pygame.draw.rect(s, p['col'], (int(p['x']), int(p['y']), sz, sz))
    @property
    def alive(self):
        return bool(self.ps)


class PopText:
    """击杀浮动文字"""
    def __init__(self, x, y, txt, col=YELLOW):
        self.x, self.y = float(x), float(y)
        self.life = 45
        self.sf = font_sm.render(txt, True, col)
    def update(self):
        self.y -= 1; self.life -= 1
    def draw(self, s):
        if self.life > 0:
            self.sf.set_alpha(min(255, self.life * 7))
            s.blit(self.sf, (int(self.x) - self.sf.get_width() // 2, int(self.y)))
    @property
    def alive(self):
        return self.life > 0


# ===================== 主游戏循环 =====================
def main():
    stars = [Star() for _ in range(120)]
    player = Player()
    bullets, enemies, explosions, pops = [], [], [], []
    laser = None
    kills = 0
    spawn_timer = 0
    spawn_interval = 50
    frame = 0
    started = False

    while True:
        # ---- 事件 ----
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()
                if not started:
                    started = True

        keys = pygame.key.get_pressed()
        frame += 1

        # ---- 逻辑更新（游戏开始后） ----
        if started:
            player.update(keys)

            # 自动射击（激光模式下暂停子弹）
            if laser is None or not laser.active:
                shot = player.shoot()
                if shot:
                    bullets.append(shot)

            for b in bullets:
                b.update()
            bullets = [b for b in bullets if b.alive]

            # 激光更新
            if laser:
                laser.update(player.rect.centerx)
                if not laser.active:
                    laser = None

            # 生成怪物（逐步加速）
            spawn_timer += 1
            if spawn_timer >= spawn_interval and len(enemies) < 30:
                spawn_timer = 0
                enemies.append(Enemy(random.choice(enemy_imgs)))
            if frame % (FPS * 15) == 0:          # 每 15 秒加快
                spawn_interval = max(18, spawn_interval - 4)

            for e in enemies:
                e.update()

            # ---- 碰撞：子弹 vs 怪物 ----
            for b in bullets:
                if not b.alive:
                    continue
                b_rect = pygame.Rect(b.x - 4, b.y - 6, 8, 12)
                for e in enemies:
                    if not e.alive:
                        continue
                    if b_rect.colliderect(e.rect):
                        b.alive = False
                        e.alive = False
                        kills += 1
                        explosions.append(Explosion(e.rect.centerx, e.rect.centery))
                        pops.append(PopText(e.rect.centerx, e.rect.top - 10, "+1"))
                        if kills % 10 == 0:      # 每 10 击杀触发 / 刷新激光
                            if laser and laser.active:
                                laser.reset()
                            else:
                                laser = Laser(player.rect.centerx)
                        break

            # ---- 碰撞：激光 vs 怪物 ----
            if laser and laser.active:
                lr = pygame.Rect(laser.x - 10, 0, 20, player.rect.top)
                for e in enemies:
                    if e.alive and lr.colliderect(e.rect):
                        e.alive = False
                        kills += 1
                        explosions.append(Explosion(e.rect.centerx, e.rect.centery))
                        pops.append(PopText(e.rect.centerx, e.rect.top - 10, "+1"))
                        if kills % 10 == 0:
                            laser.reset()

            # 清理
            enemies = [e for e in enemies if e.alive and e.rect.top < H + 50]
            for x in explosions: x.update()
            explosions = [x for x in explosions if x.alive]
            for p in pops: p.update()
            pops = [p for p in pops if p.alive]

        # ============ 绘制 ============
        screen.blit(bg_surf, (0, 0))                    # 渐变背景

        for s in stars:                                   # 星空
            s.update(); s.draw(screen)

        for x in range(0, W, 8):                         # 分界虚线
            pygame.draw.line(screen, DIV_CLR, (x, HALF_H), (min(x+4, W), HALF_H))

        for e in enemies: e.draw(screen)                  # 怪物
        for b in bullets: b.draw(screen)                  # 子弹
        if laser and laser.active:                        # 激光
            laser.draw(screen, player.rect.top)
        player.draw(screen)                               # 战机
        for x in explosions: x.draw(screen)               # 爆炸
        for p in pops: p.draw(screen)                     # 浮分
        screen.blit(scanlines, (0, 0))                    # 扫描线

        # ---- HUD 左上角 ----
        hud_h = 90 if (laser and laser.active) else 52
        hud_bg = pygame.Surface((195, hud_h), pygame.SRCALPHA)
        hud_bg.fill((0, 0, 0, 140))
        screen.blit(hud_bg, (10, 10))
        screen.blit(font_big.render(f"KILLS {kills}", True, WHITE), (22, 18))
        if laser and laser.active:
            screen.blit(font_sm.render(
                f"LASER {laser.remaining / FPS:.1f}s", True, LASER_C), (22, 60))

        # ---- 开场画面 ----
        if not started:
            ov = pygame.Surface((W, H), pygame.SRCALPHA)
            ov.fill((0, 0, 0, 170))
            screen.blit(ov, (0, 0))
            cx = W // 2
            t = font_big.render("PIXEL FIGHTER", True, (70, 170, 255))
            screen.blit(t, (cx - t.get_width() // 2, H // 2 - 90))
            for i, txt in enumerate([
                "LEFT / RIGHT  or  A / D  to move",
                "Auto-fire enabled",
                "Laser every 10 kills!",
            ]):
                t = font_sm.render(txt, True, WHITE)
                screen.blit(t, (cx - t.get_width() // 2, H // 2 - 20 + i * 35))
            if (frame // 25) % 2 == 0:
                t = font_sm.render("Press any key to start", True, YELLOW)
                screen.blit(t, (cx - t.get_width() // 2, H // 2 + 110))

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()
