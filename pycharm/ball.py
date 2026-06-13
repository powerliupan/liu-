
import math
def check_ball_collision(rect1, rect2, spd1, spd2,ball_radius):
    """
    检测两球是否发生碰撞，若碰撞则交换速度分量（弹性碰撞）。
    rect1, rect2: 两球的矩形区域
    spd1, spd2:   两球的速度列表（会被原地修改）
    """
    # 计算两球圆心坐标
    cx1, cy1 = rect1.centerx, rect1.centery
    cx2, cy2 = rect2.centerx, rect2.centery

    # 计算圆心距离
    dx = cx2 - cx1
    dy = cy2 - cy1
    distance = math.hypot(dx, dy)

    # 两球半径之和
    min_dist = ball_radius * 2

    if distance < min_dist and distance > 0:
        # ---- 位置修正：将两球沿碰撞法线方向推开，避免重叠 ----
        overlap = min_dist - distance
        nx = dx / distance  # 法线单位向量 x 分量
        ny = dy / distance  # 法线单位向量 y 分量

        # 各退一半
        rect1.centerx -= int(nx * overlap / 2)
        rect1.centery -= int(ny * overlap / 2)
        rect2.centerx += int(nx * overlap / 2)
        rect2.centery += int(ny * overlap / 2)

        # ---- 速度分解：沿法线方向交换速度分量（等质量弹性碰撞）----
        # 将各自速度投影到法线方向
        v1n = spd1[0] * nx + spd1[1] * ny   # 球1 法线方向速度
        v2n = spd2[0] * nx + spd2[1] * ny   # 球2 法线方向速度

        # 等质量弹性碰撞：交换法线方向速度分量
        # 切线方向速度分量不变
        spd1[0] += (v2n - v1n) * nx
        spd1[1] += (v2n - v1n) * ny
        spd2[0] += (v1n - v2n) * nx
        spd2[1] += (v1n - v2n) * ny

    return rect1, rect2


