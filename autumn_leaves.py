
import pygame
import random
import math


class AutumnLeaves:

    def __init__(self, width, height):

        self.w = width
        self.h = height

        rng = random.Random(47)

        self.leaves = []

        self.colors = [
            (195, 126, 48),
            (218, 166, 76),
            (168, 87, 38),
            (231, 189, 105),
            (151, 76, 40)
        ]

        for _ in range(32):

            self.leaves.append({

                "x": rng.uniform(
                    width * 0.08,
                    width * 0.95
                ),

                "y": rng.uniform(0, height),

                "speed": rng.uniform(9, 22),

                "size": rng.uniform(2, 4),

                "phase": rng.uniform(
                    0, math.tau
                ),

                "color": rng.choice(
                    self.colors
                )

            })

    def draw(self, surface, time):

        for leaf in self.leaves:

            phase = leaf["phase"]

            y = (
                leaf["y"] +
                time * leaf["speed"]
            ) % (self.h + 30) - 15

            x = leaf["x"] + math.sin(
                time * 0.7 + phase
            ) * 22

            angle = (
                time * 1.3 + phase
            )

            size = leaf["size"]

            points = []

            # Rotating leaf shape
            for i in range(4):

                a = angle + i * math.pi / 2

                radius = (
                    size * 1.5
                    if i % 2 == 0
                    else size * 0.55
                )

                points.append((

                    int(x + math.cos(a) * radius),

                    int(y + math.sin(a) * radius)

                ))

            pygame.draw.polygon(
                surface,
                leaf["color"],
                points
            )

            # Delicate central vein
            pygame.draw.line(
                surface,
                (110, 73, 35),
                points[0],
                points[2],
                1
            )
