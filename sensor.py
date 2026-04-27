import math
import pygame
from utils import lerp

PI = math.pi

class Sensor:
    def __init__(self, car):
        self.car = car
        self.rayspread = PI / 6
        self.raylength = 100
        self.raycount = 5
        self.raycolor = (255, 0, 255)
        self.rays = []
        self.readings = []
        self.draw_sensor = False  # Flag to control sensor drawing

    def update(self, screen, roadborders, traffic, camera_x=0, camera_y=0):
        self.rays = []
        self.readings = []
        self.cast_rays(screen, camera_x, camera_y)

        # Offset borders to screen coordinates
        screen_borders = [[(p[0] - camera_x, p[1] - camera_y) for p in seg] for seg in roadborders]

        for ray in self.rays:
            # Check intersection with road borders
            road_hits = [self.get_intersection(ray, border[0], border[1]) for border in screen_borders]
            road_hits = [hit for hit in road_hits if hit]

            # Check intersection with all traffic cars
            car_hits = []
            for car in traffic:
                if car == self.car:
                    continue
                car_hits.extend(self.get_car_intersections(ray, car))

            # Combine all hits
            all_hits = road_hits + car_hits

            if all_hits:
                closest_hit = min(all_hits, key=lambda h: h['offset'])
                self.readings.append(closest_hit)

                # Draw visible sensor line to hit point
                if self.draw_sensor:
                    # pygame.draw.line(screen, "white", ray[0], closest_hit['point'], 1)
                    pygame.draw.circle(screen, "white", closest_hit['point'], 3)
            else:
                self.readings.append(None)

    def cast_rays(self, screen, camera_x=0, camera_y=0):
        for i in range(self.raycount):
            ratio = i / (self.raycount - 1) if self.raycount > 1 else 0.5
            angle = lerp(self.rayspread, -self.rayspread, ratio)
            angle += PI / 2 + self.car.angle * PI / 180

            start = self.car.pos - pygame.Vector2(camera_x, camera_y)
            end = pygame.Vector2(
                start.x + self.raylength * math.cos(angle),
                start.y - self.raylength * math.sin(angle)
            )
            ray = (start, end)
            self.rays.append(ray)
            if self.draw_sensor:
                # Draw ray line
                pygame.draw.line(screen, self.raycolor, start, end, 1)

    def get_intersection(self, ray, A, B):
        C, D = ray
        denom = (B[0] - A[0]) * (D[1] - C[1]) - (B[1] - A[1]) * (D[0] - C[0])
        if abs(denom) < 1e-10:
            return None

        t = ((C[0] - A[0]) * (D[1] - C[1]) - (C[1] - A[1]) * (D[0] - C[0])) / denom
        u = ((C[0] - A[0]) * (B[1] - A[1]) - (C[1] - A[1]) * (B[0] - A[0])) / denom

        if 0 <= t <= 1 and 0 <= u <= 1:
            point = (
                lerp(A[0], B[0], t),
                lerp(A[1], B[1], t)
            )
            ray_length = pygame.Vector2(C).distance_to(D)
            hit_distance = pygame.Vector2(C).distance_to(point)
            offset = hit_distance / ray_length if ray_length != 0 else 0

            return {'point': point, 'offset': offset}
        return None

    def get_car_intersections(self, ray, car):
        hits = []
        corners = list(car.rect.topleft), list(car.rect.topright), list(car.rect.bottomright), list(car.rect.bottomleft)
        edges = [(corners[i], corners[(i+1)%4]) for i in range(4)]

        for edge in edges:
            hit = self.get_intersection(ray, edge[0], edge[1])
            if hit:
                hits.append(hit)
        return hits
