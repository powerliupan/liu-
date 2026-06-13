# import sys, pygame
#
# pygame.init()
# size = width, height = 1280, 720
# black = (0, 0, 0)
# screen = pygame.display.set_mode(size)
#
# ball = pygame.image.load("123.gif")
# radius = ball.get_width() // 2  # 球的半径
#
# ball1rect = ball.get_rect(center=(width//2 - 100, height//2))
# ball2rect = ball.get_rect(center=(width//2 + 100, height//2))
# speed1 = [10, 10]
# speed2 = [4, 4]
#
# clock = pygame.time.Clock()
#
# while True:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             sys.exit()
#
#     ball1rect = ball1rect.move(speed1)
#     ball2rect = ball2rect.move(speed2)
#
#     # 边界碰撞检测（球1）
#     if ball1rect.left < 0 or ball1rect.right > width:
#         speed1[0] = -speed1[0]
#     if ball1rect.top < 0 or ball1rect.bottom > height:
#         speed1[1] = -speed1[1]
#
#     # 边界碰撞检测（球2）
#     if ball2rect.left < 0 or ball2rect.right > width:
#         speed2[0] = -speed2[0]
#     if ball2rect.top < 0 or ball2rect.bottom > height:
#         speed2[1] = -speed2[1]
#
#     # ★ 两球相碰反弹（新增部分）
#     dx = ball1rect.centerx - ball2rect.centerx
#     dy = ball1rect.centery - ball2rect.centery
#     dist = (dx**2 + dy**2) ** 0.5
#     if dist < radius * 2 and dist > 0:
#         speed1, speed2 = speed2, speed1  # 交换速度
#
#     screen.fill(black)
#     screen.blit(ball, ball1rect)
#     screen.blit(ball, ball2rect)
#     pygame.display.flip()
#
#     clock.tick(60)
#
import sys, pygame

pygame.init()
size = width, height = 1280, 720
black = (0, 0, 0)
white = (255, 255, 255)
screen = pygame.display.set_mode(size)

ball = pygame.image.load("123.gif")
radius = ball.get_width() // 2

ballrect = ball.get_rect(center=(width // 2, height // 2))
speed = [10, 10]

# 挡板设置
paddle_width = 200
paddle_height = 20
paddle = pygame.Rect(width // 2 - paddle_width // 2, height - 50, paddle_width, paddle_height)

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

    # 鼠标控制挡板左右移动
    mouse_x, _ = pygame.mouse.get_pos()
    paddle.centerx = mouse_x
    if paddle.left < 0:
        paddle.left = 0
    if paddle.right > width:
        paddle.right = width

    ballrect = ballrect.move(speed)

    # 左右墙壁反弹
    if ballrect.left < 0 or ballrect.right > width:
        speed[0] = -speed[0]
    # 顶部墙壁反弹
    if ballrect.top < 0:
        speed[1] = -speed[1]

    # 挡板碰撞反弹
    if ballrect.colliderect(paddle) and speed[1] > 0:
        speed[1] = -speed[1]
        ballrect.bottom = paddle.top  # 防止小球粘在挡板上

    # 球掉出屏幕底部时重置到中央
    if ballrect.top > height:
        ballrect.center = (width // 2, height // 2)
        speed = [10, 10]

    screen.fill(black)
    screen.blit(ball, ballrect)
    pygame.draw.rect(screen, white, paddle)
    pygame.display.flip()

    clock.tick(60)





