def check_circle(circle1, circle2):
    """ 円の当たり判定を計算 """
    dx = circle1.position_x - circle2.position_x
    dy = circle1.position_y - circle2.position_y
    distance_squared = dx * dx + dy * dy
    radius_sum = circle1.radius + circle2.radius
    return distance_squared <= radius_sum * radius_sum