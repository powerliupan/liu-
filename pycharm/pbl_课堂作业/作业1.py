import pygame
import random
import math

pygame.init()

width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("小球碰撞")
clock = pygame.time.Clock()

ball_img = pygame.image.load("123.gif")
ball_radius = ball_img.get_width() // 2

balls = []
for i in range(3):
    balls.append({
        "x": random.randint(100, width - 100),
        "y": random.randint(100, height - 100),
        "vx": random.choice([-4, -3, 3, 4]),
        "vy": random.choice([-4, -3, 3, 4])
    })

def check_collision(b1, b2):
    dx = b1["x"] - b2["x"]
    dy = b1["y"] - b2["y"]
    dist = math.sqrt(dx * dx + dy * dy)
    if dist < ball_radius * 2:
        b1["vx"], b2["vx"] = b2["vx"], b1["vx"]
        b1["vy"], b2["vy"] = b2["vy"], b1["vy"]
        overlap = ball_radius * 2 - dist
        if dist > 0:
            b1["x"] += dx / dist * overlap / 2
            b1["y"] += dy / dist * overlap / 2
            b2["x"] -= dx / dist * overlap / 2
            b2["y"] -= dy / dist * overlap / 2

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for ball in balls:
        ball["x"] += ball["vx"]
        ball["y"] += ball["vy"]
        if ball["x"] - ball_radius <= 0 or ball["x"] + ball_radius >= width:
            ball["vx"] = -ball["vx"]
        if ball["y"] - ball_radius <= 0 or ball["y"] + ball_radius >= height:
            ball["vy"] = -ball["vy"]

    for i in range(len(balls)):
        for j in range(i + 1, len(balls)):
            check_collision(balls[i], balls[j])

    screen.fill((0, 0, 0))
    for ball in balls:
        rect = ball_img.get_rect(center=(int(ball["x"]), int(ball["y"])))
        screen.blit(ball_img, rect)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
