
import pygame
import random
import math
import config as C


def add_vegetation(surface):

    w, h = surface.get_size()
    rng = random.Random(C.SEED + 25)

    layer = pygame.Surface(
        (w, h), pygame.SRCALPHA
    )

    # Natural grass colour palette
    grass_colors = [
        (24, 43, 25),
        (39, 67, 31),
        (64, 94, 39),
        (96, 125, 48),
        (142, 158, 69),
        (181, 183, 94)
    ]

    # Layered grass blades
    for _ in range(4500):

        x = rng.randrange(w)

        edge = (
            h * 0.83
            + math.sin(x * 0.012) * 20
            + math.sin(x * 0.037) * 6
        )

        y = rng.randint(int(edge), h)

        depth = (y - edge) / (h - edge)

        length = rng.randint(
            3, 8 + int(depth * 12)
        )

        bend = rng.randint(-5, 5)

        color = rng.choice(grass_colors)

        pygame.draw.lines(
            layer,
            color,
            False,
            [
                (x, y),
                (x + bend // 3, y - length // 2),
                (x + bend, y - length)
            ],
            1
        )

    # Small natural stones
    for _ in range(45):

        x = rng.randrange(w)
        y = rng.randint(int(h * 0.89), h)

        radius = rng.randint(2, 5)

        pygame.draw.ellipse(
            layer,
            (43, 49, 35),
            (x, y, radius * 2, radius)
        )

        pygame.draw.line(
            layer,
            (101, 111, 73),
            (x + 1, y),
            (x + radius, y),
            1
        )

    # Delicate wildflowers
    flower_colors = [
        (242, 224, 167),
        (255, 238, 193),
        (211, 181, 196),
        (177, 165, 211),
        (235, 195, 91)
    ]

    for _ in range(160):

        x = rng.randrange(w)

        edge = (
            h * 0.83
            + math.sin(x * 0.012) * 20
            + math.sin(x * 0.037) * 6
        )

        y = rng.randint(int(edge) + 5, h)

        length = rng.randint(5, 16)
        bend = rng.randint(-3, 3)

        fx = x + bend
        fy = y - length

        # Flower stem
        pygame.draw.line(
            layer,
            (75, 111, 48),
            (x, y),
            (fx, fy),
            1
        )

        # Tiny leaves
        pygame.draw.line(
            layer,
            (120, 145, 63),
            (x, y - length // 2),
            (x + 3, y - length // 2 - 3),
            1
        )

        color = rng.choice(flower_colors)

        # Flower petals
        for angle in range(0, 360, 72):

            a = math.radians(angle)

            px = int(fx + math.cos(a) * 2)
            py = int(fy + math.sin(a) * 2)

            pygame.draw.circle(
                layer, color, (px, py), 1
            )

        # Golden flower centre
        pygame.draw.circle(
            layer,
            (226, 177, 62),
            (fx, fy),
            1
        )

    surface.blit(layer, (0, 0))

    return surface
