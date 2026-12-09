
import pygame
import random
import math
import numpy as np
import config as C


def create_tree():

    w, h = C.WIDTH, C.HEIGHT
    rng = random.Random(C.SEED + 10)

    tree = pygame.Surface((w, h), pygame.SRCALPHA)

    def point(x, y):
        return int(x * w), int(y * h)

    def curve(points, steps=100):

        result = []

        for i in range(steps + 1):

            t = i / steps
            u = 1 - t

            x = (
                u**3 * points[0][0]
                + 3 * u**2 * t * points[1][0]
                + 3 * u * t**2 * points[2][0]
                + t**3 * points[3][0]
            )

            y = (
                u**3 * points[0][1]
                + 3 * u**2 * t * points[1][1]
                + 3 * u * t**2 * points[2][1]
                + t**3 * points[3][1]
            )

            result.append(point(x, y))

        return result

    def branch(points, start_width, end_width):

        coords = curve(points)

        for i, pos in enumerate(coords):

            t = i / (len(coords) - 1)

            radius = max(
                1,
                int(start_width * (1 - t)
                    + end_width * t)
            )

            pygame.draw.circle(
                tree, (25, 29, 20),
                pos, radius
            )

            pygame.draw.circle(
                tree, (57, 53, 31),
                (pos[0] + radius // 4, pos[1]),
                max(1, radius * 2 // 3)
            )

            pygame.draw.circle(
                tree, (79, 72, 40),
                (pos[0] + radius // 2, pos[1]),
                max(1, radius // 4)
            )

    # Thick, naturally curved trunk
    branch([
        (0.025, 0.91),
        (0.22, 0.63),
        (-0.025, 0.32),
        (0.35, 0.06)
    ], 34, 13)

    # Large curved branches
    branches = [

        ([
            (0.11, 0.43),
            (0.25, 0.12),
            (0.61, 0.13),
            (0.96, 0.19)
        ], 17, 2),

        ([
            (0.17, 0.28),
            (0.34, 0.03),
            (0.64, 0.01),
            (0.99, 0.08)
        ], 14, 2),

        ([
            (0.29, 0.18),
            (0.43, 0.13),
            (0.60, 0.28),
            (0.82, 0.27)
        ], 9, 1),

        ([
            (0.20, 0.23),
            (0.10, 0.11),
            (0.07, 0.04),
            (-0.03, 0.01)
        ], 10, 1),

        ([
            (0.48, 0.15),
            (0.65, 0.07),
            (0.77, 0.02),
            (1.03, 0.03)
        ], 7, 1)
    ]

    for points, start, end in branches:
        branch(points, start, end)

    # Natural bark texture
    for _ in range(8500):

        px = rng.randrange(w)
        py = rng.randrange(h)

        color = tree.get_at((px, py))

        if color.a == 0:
            continue

        if color.g > 90:
            continue

        shade = rng.randint(-18, 20)

        bark = tuple(
            max(0, min(255, c + shade))
            for c in color[:3]
        )

        pygame.draw.line(
            tree, bark,
            (px, py),
            (px, py + rng.randint(1, 4))
        )

    # Curved exposed roots
    for i in range(5):

        branch([
            (0.035, 0.87),
            (0.10, 0.90),
            (0.12 + i * 0.025, 0.91),
            (0.16 + i * 0.035, 0.96)
        ], max(2, 9 - i), 1)

    # Foliage colour palette
    palette = [
        (12, 34, 23),
        (22, 53, 29),
        (38, 77, 35),
        (61, 104, 43),
        (89, 135, 52),
        (127, 161, 67),
        (173, 192, 89),
        (219, 218, 128)
    ]

    # Irregular foliage clusters
    clusters = [
        (0.04, 0.05, 0.15, 0.12),
        (0.21, 0.04, 0.15, 0.10),
        (0.40, 0.02, 0.16, 0.09),
        (0.65, 0.04, 0.13, 0.09),
        (0.91, 0.06, 0.17, 0.13),
        (0.06, 0.23, 0.09, 0.15),
        (0.31, 0.16, 0.10, 0.07),
        (0.57, 0.13, 0.10, 0.06),
        (0.94, 0.23, 0.10, 0.13)
    ]

    for cx, cy, rx, ry in clusters:

        for _ in range(1800):

            angle = rng.uniform(0, math.tau)
            radius = math.sqrt(rng.random())

            x = cx + math.cos(angle) * rx * radius
            y = cy + math.sin(angle) * ry * radius

            px, py = point(x, y)

            if not (0 <= px < w and 0 <= py < h):
                continue

            color = rng.choices(
                palette,
                weights=[9, 14, 20, 22, 17, 10, 6, 2]
            )[0]

            pygame.draw.line(
                tree, color,
                (px, py),
                (
                    px + rng.randint(-2, 2),
                    py + rng.randint(1, 4)
                )
            )

    # Hanging willow foliage
    for _ in range(280):

        cx, cy, rx, ry = rng.choice(clusters)

        x = cx + rng.uniform(-rx, rx)
        y = cy + rng.uniform(0, ry)

        length = rng.uniform(0.05, 0.24)
        phase = rng.uniform(0, math.tau)

        for j in range(0, int(length * h), 2):

            t = j / h

            lx = x + math.sin(
                t * 17 + phase
            ) * 0.015

            ly = y + t

            px, py = point(lx, ly)

            if not (0 <= px < w and 0 <= py < h):
                continue

            color = rng.choices(
                palette,
                weights=[8, 12, 20, 24, 18, 10, 6, 2]
            )[0]

            pygame.draw.line(
                tree, color,
                (px, py),
                (
                    px + rng.randint(-3, 3),
                    py + rng.randint(2, 5)
                )
            )

    return tree

