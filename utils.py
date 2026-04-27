import pygame
import math
def draw_road(screen, road_rect):
    pygame.draw.rect(screen, (50, 50, 50), road_rect)

def draw_line(screen, start_pos, end_pos, color=(255, 255, 255), width=2):
    pygame.draw.line(screen, color, start_pos, end_pos, width)

def translate_point(point , angle , radius):
        x = point[0] + radius * math.cos(angle)
        y = point[1] + radius * math.sin(angle)
        return (x, y)

def get_angle(start, end, degree = False):
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    angle_rad = math.atan2(dy, dx)
    angle_deg = -math.degrees(angle_rad)
    if degree:
        return angle_deg
    return angle_rad

def get_hypotenuse(start, end):
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    return math.hypot(dx, dy)
def lerp(start, end, t):
    """Linear interpolation between start and end."""
    return start + (end - start) * t

def check_collision(car, cars):
    for other_car in cars:
        if car != other_car and car.rect.colliderect(other_car.rect):
            car.damage = True  # Mark the other car as damaged
            # car.damage = True  # Mark the current car as damaged
            return True
    return None

def get_intersection(A, B, C, D):
        denominator = (B[0] - A[0]) * (D[1] - C[1]) - (B[1] - A[1]) * (D[0] - C[0])

        if abs(denominator) < 1e-10:
            return None

        t = ((C[0] - A[0]) * (D[1] - C[1]) - (C[1] - A[1]) * (D[0] - C[0])) / denominator
        u = ((C[0] - A[0]) * (B[1] - A[1]) - (C[1] - A[1]) * (B[0] - A[0])) / denominator

        # Only return intersection if it's within both line segments
        if 0 <= t <= 1 and 0 <= u <= 1:
            return {
                'x': lerp(A[0], B[0], t),
                'y': lerp(A[1], B[1], t),
                'offset': t
            }

        return None

def line_intersection(A, B, C, D):
        denominator = (B[0] - A[0]) * (D[1] - C[1]) - (B[1] - A[1]) * (D[0] - C[0])

        if abs(denominator) < 1e-10:
            return None

        t = ((C[0] - A[0]) * (D[1] - C[1]) - (C[1] - A[1]) * (D[0] - C[0])) / denominator
        u = ((C[0] - A[0]) * (B[1] - A[1]) - (C[1] - A[1]) * (B[0] - A[0])) / denominator

        # Only return intersection if it's within both line segments
        if 0 <= t <= 1 and 0 <= u <= 1:
            return (
                lerp(A[0], B[0], t),
                 lerp(A[1], B[1], t),
            )

        return None