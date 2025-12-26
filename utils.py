import math
def distance(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)
def wrap_angle(theta):
    while theta > math.pi:
        theta -= 2 * math.pi
    while theta < -math.pi:
        theta += 2 * math.pi
    return theta
def rotate_point(point, yaw):
    x, y = point
    x_new = x * math.cos(yaw) - y * math.sin(yaw)
    y_new = x * math.sin(yaw) + y * math.cos(yaw)
    return (x_new, y_new)
def transform_points(points, translation, yaw):
    transformed = []
    tx, ty = translation

    for p in points:
        rp = rotate_point(p, yaw)
        transformed.append((rp[0] + tx, rp[1] + ty))

    return transformed
def moving_average(signal, window_size):
    smoothed = []

    for i in range(len(signal)):
        start = max(0, i - window_size + 1)
        window = signal[start:i+1]
        smoothed.append(sum(window) / len(window))

    return smoothed
