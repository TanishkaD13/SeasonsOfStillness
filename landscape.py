
import pygame
import numpy as np
import random
import math
import config as C

from water import create_water


def create_landscape():

    w, h = C.WIDTH, C.HEIGHT
    rng = random.Random(C.SEED)

    surface = pygame.Surface((w, h))

    horizon = int(h * 0.46)
    shore = int(h * 0.83)

    # Atmospheric sky gradient
    for y in range(horizon):

        t = y / horizon

        color = tuple(
            int(a + (b - a) * t)
            for a, b in zip(
                C.SKY_TOP, C.SKY_BOTTOM
            )
        )

        pygame.draw.line(
            surface, color, (0, y), (w, y)
        )

    # Soft atmospheric sunlight
    glow = pygame.Surface(
        (w, h), pygame.SRCALPHA
    )

    sx = int(w * 0.76)
    sy = int(h * 0.29)

    for radius in range(150, 5, -3):

        alpha = int(
            3 + 15 * (1 - radius / 150)
        )

        pygame.draw.circle(
            glow,
            (255, 235, 175, alpha),
            (sx, sy),
            radius
        )

    surface.blit(glow, (0, 0))

    # Atmospheric mountain palette
    mountain_colors = [
        (155, 181, 155),
        (132, 166, 145),
        (107, 150, 131),
        (78, 128, 113),
        (52, 104, 92)
    ]

    # Layered organic mountains
    for layer in range(5):

        points = [(0, horizon)]

        base = horizon - 85 + layer * 17

        for x in range(0, w + 5, 3):

            y = base

            y += math.sin(
                x * 0.014 + layer * 1.7
            ) * 22

            y += math.sin(
                x * 0.032 + layer
            ) * 9

            y += math.sin(
                x * 0.065 + layer * 2
            ) * 3

            points.append((x, int(y)))

        points.extend([
            (w, horizon),
            (0, horizon)
        ])

        pygame.draw.polygon(
            surface,
            mountain_colors[layer],
            points
        )

    # Distant atmospheric mist
    mist = pygame.Surface(
        (w, h), pygame.SRCALPHA
    )

    for y in range(horizon - 35, horizon):

        alpha = int(
            22 * (y - horizon + 35) / 35
        )

        pygame.draw.line(
            mist,
            (196, 218, 181, alpha),
            (0, y),
            (w, y)
        )

    surface.blit(mist, (0, 0))

    # Smooth lake gradient
    for y in range(horizon, h):

        depth = min(
            1.0,
            (y - horizon) / (shore - horizon)
        )

        color = tuple(
            int(a + (b - a) * depth)
            for a, b in zip(
                C.WATER_LIGHT,
                C.WATER_DEEP
            )
        )

        pygame.draw.line(
            surface,
            color,
            (0, y),
            (w, y)
        )

    # New advanced water engine
    surface = create_water(surface)

    # Organic foreground shoreline
    points = [(0, h)]

    for x in range(0, w + 5, 4):

        y = shore

        y += math.sin(x * 0.012) * 20
        y += math.sin(x * 0.037) * 6

        points.append((x, int(y)))

    points.append((w, h))

    pygame.draw.polygon(
        surface,
        (25, 48, 28),
        points
    )

    # Detailed foreground grass
    grass_colors = [
        (32, 62, 33),
        (48, 82, 37),
        (70, 105, 43),
        (103, 130, 55),
        (145, 158, 73),
        (19, 38, 25)
    ]

    for _ in range(8500):

        x = rng.randrange(w)

        edge = shore

        edge += math.sin(x * 0.012) * 20
        edge += math.sin(x * 0.037) * 6

        y = rng.randint(int(edge), h)

        size = rng.randint(1, 7)

        pygame.draw.line(
            surface,
            rng.choice(grass_colors),
            (x, y),
            (
                x + rng.randint(-2, 2),
                y - size
            )
        )

    # Fine cinematic grain
    pixels = pygame.surfarray.array3d(
        surface
    ).astype(np.float32)

    noise_rng = np.random.default_rng(
        C.SEED
    )

    noise = noise_rng.normal(
        0, 2, (w, h, 1)
    )

    pixels = np.clip(
        pixels + noise,
        0, 255
    ).astype(np.uint8)

    return pygame.surfarray.make_surface(
        pixels
    )

