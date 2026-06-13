# mian.ball
import pygame
import sys
from  ball import check_ball_collision
from pycharm.PopBall_WinBall import ballrect

ball_Number =int(input("小球数量"))
pygame.init()
##设置窗口尺寸，定义元组。元组赋值是Python的特性
size = width, height = 1280, 720
speed = [10, 8]
backView = (25, 102, 173)  # 定义背景颜色
clock = pygame.time.Clock()

screen = pygame.display.set_mode(size)
pygame.display.set_caption("移动小球展示的游戏")

ball = pygame.image.load("123.gif")
for i in range(ball_Number):
    ballrect[i] =ball.get_rect()
    ballrect[i].center = (width // 2, height // 2)



# 获取小球半径（假设小球图片为圆形，取宽高较小值的一半）
ball_radius = min(ball.get_width(), ball.get_height()) // 2



# 进入无穷循环体
running = True
while running:
    clock.tick(60)
    screen.fill(backView)
    for event in pygame.event.get():       # 获取并处理所有事件
        if event.type == pygame.QUIT:      # 检查事件类型是否为窗口关闭事件
            pygame.quit()                  # 退出 Pygame 模块
            sys.exit()                     # 退出 Python 程序
    for i in range (ball_Number):
    # 移动小球1
        ballrect[i] = ballrect[i].move(speed)
        if ballrect[i].left < 0 or ballrect[i].right > width:
            speed[0] = -speed[0]
        if ballrect[i].top < 0 or ballrect[i].bottom > height:
            speed[1] = -speed[1]

    for i in range (ball_Number):
        ballrect[i] = check_ball_collision(ballrect[i], speed,ball_radius)

        screen.blit(ball, ballrect[i])
        pygame.display.flip()


