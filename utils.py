import math

def distance(x1, y1, x2, y2):
    return math.hypot(x2 - x1, y2 - y1)

def normalize_angle(angle):
    """Keep angle within -pi to pi"""
    while angle > math.pi:
        angle -= 2 * math.pi
    while angle < -math.pi:
        angle += 2 * math.pi
    return angle

def clamp(value, min_value, max_value):
    return max(min_value, min(value, max_value))
