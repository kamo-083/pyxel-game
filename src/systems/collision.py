def check_circle(circle1, circle2):
    """ 円の当たり判定を計算 """
    dx = circle1.position_x - circle2.position_x
    dy = circle1.position_y - circle2.position_y
    distance_squared = dx * dx + dy * dy
    radius_sum = circle1.radius + circle2.radius
    return distance_squared <= radius_sum * radius_sum


def closest_point_on_segment(point_x, point_y, start, end):
    """点から線分上の最近接点を求める。"""
    start_x, start_y = start
    end_x, end_y = end
    segment_x = end_x - start_x
    segment_y = end_y - start_y
    segment_length_squared = segment_x * segment_x + segment_y * segment_y

    if segment_length_squared == 0:
        return start

    point_vector_x = point_x - start_x
    point_vector_y = point_y - start_y
    t = (point_vector_x * segment_x + point_vector_y * segment_y) / segment_length_squared
    t = max(0, min(1, t))

    return (
        start_x + segment_x * t,
        start_y + segment_y * t,
    )


def check_capsule_circle(capsule, circle):
    """カプセルと円の当たり判定を計算する。"""
    start, end = capsule.get_segment()
    closest_x, closest_y = closest_point_on_segment(
        circle.position_x,
        circle.position_y,
        start,
        end,
    )
    dx = circle.position_x - closest_x
    dy = circle.position_y - closest_y
    radius_sum = capsule.radius + circle.radius

    return dx * dx + dy * dy <= radius_sum * radius_sum
