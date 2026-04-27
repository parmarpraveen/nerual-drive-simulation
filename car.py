import pygame
import math
from typing import List, Tuple, Optional
from utils import line_intersection
from sensor import Sensor
from controls import Controls
from network import NeuralNetwork, Level
from visualizer import NeuralNetworkVisualizer


class Car:
    """
    Represents a car in the simulation.

    Cars can be controlled by AI (neural network), keyboard input, or dummy logic.
    They navigate a curved road while avoiding collisions with road borders and other cars.

    Attributes:
        pos (pygame.Vector2): Current position of the car.
        rect (pygame.Rect): Bounding rectangle for rendering.
        width (int): Width of the car in pixels.
        height (int): Height of the car in pixels.
        color (Tuple[int, int, int]): RGB color of the car.
        speed (float): Current speed of the car.
        acceleration (float): Acceleration value per frame.
        friction (float): Friction coefficient applied each frame.
        max_speed (float): Maximum achievable speed.
        angle (float): Current rotation angle in degrees.
        turn_speed (float): Rate of rotation per frame.
        damage (bool): True if car collided with road border.
        controltype (str): Control type: 'AI', 'keyboard', or 'dummy'.
        sensor (Optional[Sensor]): Ray-casting sensor for AI input (None for dummies).
        controls (Controls): Current control inputs (forward, left, right, backward).
        brain (Optional[NeuralNetwork]): Neural network for AI control.
    """

    def __init__(self, x: float, y: float, width: int, height: int,
                 color: Tuple[int, int, int], controltype: str) -> None:
        """
        Initialize a car.

        Args:
            x: Initial X position.
            y: Initial Y position.
            width: Car width in pixels.
            height: Car height in pixels.
            color: RGB color tuple.
            controltype: One of 'AI', 'keyboard', or 'dummy'.
        """
        self.pos = pygame.Vector2(x, y)
        self.rect = pygame.Rect(x, y, width, height)
        self.width = width
        self.height = height
        self.color = color
        self.speed = 0
        self.acceleration = 0.1
        self.friction = 0.05
        self.max_speed = 4
        self.angle = 0
        self.turn_speed = 1.5
        self.damage = False
        self.controltype = controltype
        self.sensor = Sensor(self) if controltype != 'dummy' else None
        self.controls = Controls()
        self.brain = NeuralNetwork([self.sensor.raycount,6, 4]) if controltype != 'dummy' else None

    def update(self):
        if self.damage:
            self.color = (250, 200, 200)
            return
        if self.controltype == 'keyboard':
            self.controls.update()
        elif self.controltype == 'dummy':
            self.max_speed = 2
            self.controls.forward = True
        self._move()

    def draw(self, screen, roadborders, traffic, camera_x=0, camera_y=0):
        car_surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        car_surface.fill(self.color)
        rotated_surface = pygame.transform.rotate(car_surface, self.angle)
        self.rect = rotated_surface.get_rect(center=(self.pos.x - camera_x, self.pos.y - camera_y))
        screen.blit(rotated_surface, self.rect)
        # Offset borders to screen coordinates for collision check
        screen_borders = [[(p[0] - camera_x, p[1] - camera_y) for p in seg] for seg in roadborders]
        self.collosion_with_road(self.rect, screen_borders)

        if self.sensor:
            self.sensor.update(screen, roadborders, traffic, camera_x, camera_y)
            offset = [0 if s is None else 1-s['offset'] for s in self.sensor.readings]
            output = self.brain.feedforward(offset)
            if self.controltype == 'AI':
                self.controls.forward = output[0]
                self.controls.left = output[1]
                self.controls.right = output[2]
                self.controls.backward = output[3]

    def _move(self):
        if abs(self.speed) > 0.1:
            direction = 1 if self.speed > 0 else -1
            if self.controls.left:
                self.angle += self.turn_speed * direction
            if self.controls.right:
                self.angle -= self.turn_speed * direction

        if self.controls.forward:
            self.speed += self.acceleration
        if self.controls.backward:
            self.speed -= self.acceleration

        self.speed = max(-self.max_speed, min(self.speed, self.max_speed))
        self.speed = max(0, self.speed - self.friction) if self.speed > 0 else min(0, self.speed + self.friction)

        direction_vector = pygame.Vector2(0, -1).rotate(-self.angle)
        self.pos += direction_vector * self.speed

    def collosion_with_road(self, rect, roadborders):
        # Use the rotated rectangle edges for precise collision instead of
        # the axis-aligned bounding box (rect.clipline) which triggers early.
        cx, cy = rect.center
        w, h = self.width, self.height
        ang = math.radians(self.angle)

        # Local corners relative to center
        local = [(-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2)]
        corners = []
        for lx, ly in local:
            rx = lx * math.cos(ang) - ly * math.sin(ang)
            ry = lx * math.sin(ang) + ly * math.cos(ang)
            corners.append((cx + rx, cy + ry))

        # Check each edge of the rotated rect against road border segments
        for i in range(4):
            A = corners[i]
            B = corners[(i + 1) % 4]
            for seg in roadborders:
                C, D = seg
                if line_intersection(A, B, C, D):
                    self.damage = True
                    self.speed = 0
                    return True
        return False
