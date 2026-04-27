import math
import random
import pygame
from typing import List, Tuple
from utils import *


class Road:
    """
    Procedurally generated infinite curved road.

    The road generates new segments ahead of the camera and culls old ones for performance.
    Uses smooth random-walk curvature to create realistic bends.

    Attributes:
        x (float): Center X position of the road.
        width (float): Width of the road in pixels.
        lanecount (int): Number of lanes.
        points (List[Tuple[float, float]]): Center points defining the road path.
        borders (List[List[Tuple[float, float]]]): Left and right edge segments for collision.
        left_poly (List[Tuple[float, float]]): Left edge points for polygon rendering.
        right_poly (List[Tuple[float, float]]): Right edge points for polygon rendering.
    """

    def __init__(self, x: float, width: float, lanecount: int = 2) -> None:
        """
        Initialize the road.

        Args:
            x: Center X coordinate.
            width: Road width in pixels.
            lanecount: Number of lanes (default 2).
        """
        self.x = x
        self.width = width
        self.lanecount = lanecount
        self.color = (50, 50, 50)
        self.dash_color = (200, 200, 200)

        # Generation settings
        self.segment_length = 40  # Length of each road segment
        self.visible_buffer = 1500 # How far ahead to generate
        self.last_angle = -math.pi / 2 # Start pointing Up
        self.curve_intensity = 0.0

        # State
        self.points = [] # Center points of the road
        self.borders = [] # List of line segments for collision [(p1, p2), (p3, p4)...]

        # Initialize a straight starting strip
        self.init_road()

    def init_road(self):
        # Generate initial straight road from y=1000 down to y=-500
        start_y = 1000
        for i in range(20):
            self.points.append((self.x, start_y - i * self.segment_length))
        self.update_borders()

    def update(self, camera_y, screen_height):
        """
        Generates new points ahead of camera and removes old points.
        Call this in your game loop.
        """
        # 1. Generate new segments if the end of the road is coming into view
        last_point = self.points[-1]
        threshold = camera_y - self.visible_buffer

        while last_point[1] > threshold:
            self.add_segment()
            last_point = self.points[-1]

        # 2. Cleanup old segments that are far below the camera
        # Keep points until they are well off screen (camera_y + screen_height + buffer)
        cutoff = camera_y + screen_height + 200

        # Find index of first point that is ABOVE the cutoff (remember Y decreases going up)
        # We want to keep points where y < cutoff
        valid_start_index = 0
        for i, p in enumerate(self.points):
            if p[1] < cutoff:
                valid_start_index = max(0, i - 1) # Keep one extra for connection
                break

        if valid_start_index > 0:
            self.points = self.points[valid_start_index:]

        # 3. Recalculate collision borders for the current set of points
        self.update_borders()

    def add_segment(self):
        last_x, last_y = self.points[-1]

        # Randomly adjust curvature (Inertia-based random walk)
        # Change angle slightly
        self.curve_intensity += random.uniform(-0.02, 0.02)

        # Dampen the curve to prevent loops or extreme turns
        self.curve_intensity = max(-0.08, min(0.08, self.curve_intensity))

        # Apply strict limits to angle to keep road going generally UP
        self.last_angle += self.curve_intensity
        max_angle = -math.pi/2 + 0.8
        min_angle = -math.pi/2 - 0.8
        self.last_angle = max(min_angle, min(max_angle, self.last_angle))

        # Calculate new point
        new_x = last_x + math.cos(self.last_angle) * self.segment_length
        new_y = last_y + math.sin(self.last_angle) * self.segment_length

        self.points.append((new_x, new_y))

    def update_borders(self):
        """
        Calculates the left and right borders based on the center points.
        Stores them as a list of segments [(p1, p2)] for collision detection.
        """
        if len(self.points) < 2:
            return

        self.borders = [] # Reset borders

        # These are for drawing the polygon
        self.left_poly = []
        self.right_poly = []

        for i in range(len(self.points) - 1):
            p1 = self.points[i]
            p2 = self.points[i+1]

            # Get vector and angle
            angle = math.atan2(p2[1] - p1[1], p2[0] - p1[0])

            # Calculate perpendicular offsets for width
            dx = math.sin(angle) * (self.width / 2)
            dy = math.cos(angle) * (self.width / 2)

            # Current segment vertices
            l1 = (p1[0] + dx, p1[1] - dy)
            r1 = (p1[0] - dx, p1[1] + dy)
            l2 = (p2[0] + dx, p2[1] - dy)
            r2 = (p2[0] - dx, p2[1] + dy)

            # Store for drawing
            if i == 0:
                self.left_poly.append(l1)
                self.right_poly.append(r1)
            self.left_poly.append(l2)
            self.right_poly.append(r2)

            # Store segments for collision (Left Wall and Right Wall)
            self.borders.append([l1, l2]) # Left segment
            self.borders.append([r1, r2]) # Right segment

    def get_lane_center(self, lane_index):
        # Returns global X center relative to the START of the road (simplification)
        # For a curved road, cars should track the curve, but for initialization
        # we just return the center of the first segment.
        start_x = self.points[0][0]
        lane_width = self.width / self.lanecount
        return start_x - self.width/2 + lane_width/2 + (lane_index * lane_width)

    def draw(self, screen, pygame, camera_x=0, camera_y=0):
        if len(self.points) < 2:
            return

        # 1. Draw the Road Polygon
        # Adjust points by camera_y for rendering
        def to_screen(p):
            return (p[0] - camera_x, p[1] - camera_y)

        poly_points = [to_screen(p) for p in self.left_poly] + \
                      [to_screen(p) for p in reversed(self.right_poly)]

        pygame.draw.polygon(screen, self.color, poly_points)

        # 2. Draw Lane Markers
        for i in range(len(self.points) - 1):
            p1 = self.points[i]
            p2 = self.points[i+1]

            # Interpolate lane positions
            for j in range(1, self.lanecount):
                t = j / self.lanecount

                # We need the perpendicular offset again to find the inner lane points
                angle = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
                dx = math.sin(angle) * (self.width / 2)
                dy = math.cos(angle) * (self.width / 2)

                # Left and Right edges of this segment
                l1 = (p1[0] + dx, p1[1] - dy)
                r1 = (p1[0] - dx, p1[1] + dy)
                l2 = (p2[0] + dx, p2[1] - dy)
                r2 = (p2[0] - dx, p2[1] + dy)

                # Lerp to find the lane marker start and end
                lane_start = (lerp(l1[0], r1[0], t), lerp(l1[1], r1[1], t))
                lane_end = (lerp(l2[0], r2[0], t), lerp(l2[1], r2[1], t))

                # Draw Dash
                if i % 2 == 0: # Simple dash logic based on segment index
                    pygame.draw.line(screen, self.dash_color,
                                     to_screen(lane_start),
                                     to_screen(lane_end), 2)

        # 3. Draw Borders (Visual Debug)
        # for b in self.borders:
        #     pygame.draw.line(screen, (255, 0, 0), to_screen(b[0]), to_screen(b[1]), 2)

    def reset(self):
        self.points = []
        self.borders = []
        self.init_road()