import numpy as np

def calculate_angle(a, b, c):
    a = np.array(a[:2])
    b = np.array(b[:2])
    c = np.array(c[:2])

    rad = np.arctan2(a[1] - b[1], a[0] - b[0]) - np.arctan2(c[1] - b[1], c[0] - b[0])
    degr = np.abs(np.degrees(rad))
    if (degr > 180):
        degr -= 180
    return round(degr, 1)

def calculate_distance_x(a, b):
    a = np.array(a[:2])
    b = np.array(b[:2])

    return np.abs(a[0] - b[0])

def calculate_velocity(cur_pos, prev_pos, fps):
    cur_pos = np.array(cur_pos[:2])
    prev_pos = np.array(prev_pos[:2])

    distance = cur_pos[1] - prev_pos[1]
    velocity = distance * fps
    return velocity

def detect_assym(left_point, right_point, threshold=7):
    left_point = np.array(left_point[:2])
    right_point = np.array(right_point[:2])

    delta_y = left_point[1] - right_point[1]
    delta_x = left_point[0] - right_point[0]
    rad = np.arctan2(delta_y, delta_x)
    degr = np.abs(np.degrees(rad))
    if (degr > 90):
        degr = 180 - degr

    if degr > threshold:
        return True
    else:
        return False
    
