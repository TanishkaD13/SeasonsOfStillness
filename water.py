
import pygame
import numpy as np
import random
import math
import config as C


def create_water(surface):

    w, h = surface.get_size()
    rng = random.Random(C.SEED + 50)

    horizon = int(h * 0.46)
    shore = int(h * 0.83)

    water = pygame.Surface((w, h), pygame.SRCALPHA)

    sun_x = w * 0.76

    for _ in range(3200):

        y = rng.randint(horizon, shore - 1)
        x = rng.randrange(w)

        depth = (y - horizon) / (shore - horizon)

        # Perspective-based ripple length
        length = rng.randint(
            1, 3 + int(depth * 22)
        )

        # Organic wave pattern
        wave = (
            math.sin(x * 0.025 + y * 0.13)
            + math.sin(x * 0.011 - y * 0.08)
        ) / 2

        # Golden reflection path
        spread = w * (0.06 + depth * 0.18)

        reflection = math.exp(
            -((x - sun_x) / spread) ** 2
        )

        if rng.random() < reflection * 0.65:

            color = rng.choice([
                (255, 235, 173, 150),
                (230, 220, 157, 130),
                (194, 215, 164, 120),
                (255, 245, 205, 170)
            ])

        elif wave > 0:

            color = rng.choice([
                (113, 185, 167, 95),
                (86, 161, 151, 100),
                (151, 201, 177, 90)
            ])

        else:

            color = rng.choice([
                (12, 55, 59, 100),
                (20, 75, 78, 110),
                (30, 91, 89, 90)
            ])

        pygame.draw.line(
            water,
            color,
            (x, y),
            (min(w - 1, x + length), y),
            1
        )

    surface.blit(water, (0, 0))

    return surface
