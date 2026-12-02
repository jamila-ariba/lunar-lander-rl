import pygame
import math


def rotate_point(point, angle):
    """Rotate a point around the rocket center."""
    x, y = point
    cos_a = math.cos(angle)
    sin_a = math.sin(angle)
    return (
        x * cos_a - y * sin_a,
        x * sin_a + y * cos_a
    )


def draw_polygon(surface, color, points, center, angle):
    rotated_points = []
    for point in points:
        rx, ry = rotate_point(point, angle)
        rotated_points.append(
            (int(center[0] + rx), int(center[1] + ry))
        )
    pygame.draw.polygon(surface, color, rotated_points)


def draw_rocket(surface, center, angle, main_thrust=False):
    """
    Draw a larger, better-proportioned vector rocket
    that cleanly covers the original lander body.
    """

    # Colors
    blue = (65, 75, 220)
    yellow = (235, 230, 70)
    purple = (130, 100, 220)
    orange = (255, 150, 30)
    red = (255, 70, 30)

    
    draw_polygon(
        surface, blue,
        [
            (-17, 20), (-17, -13),
            (-13, -26), (0, -45),
            (13, -26), (17, -13),
            (17, 20)
        ],
        center, angle
    )

    
    wx, wy = rotate_point((0, -26), angle)
    pygame.draw.circle(
        surface, yellow,
        (int(center[0] + wx), int(center[1] + wy)),
        9
    )
    pygame.draw.circle(
        surface, blue,
        (int(center[0] + wx), int(center[1] + wy)),
        5
    )

    
    draw_polygon(
        surface, purple,
        [
            (-13, 20), (13, 20),
            (11, 33), (-11, 33)
        ],
        center, angle
    )

    
    if main_thrust:
        draw_polygon(
            surface, orange,
            [
                (-7, 33), (7, 33),
                (4, 44), (0, 54), (-4, 44)
            ],
            center, angle
        )
        draw_polygon(
            surface, red,
            [
                (-3, 33), (3, 33),
                (0, 46)
            ],
            center, angle
        )