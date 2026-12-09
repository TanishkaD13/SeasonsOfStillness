
import pygame
import random
import math


class Snowfall:

    def __init__(self, width, height):

        self.w = width
        self.h = height

        rng = random.Random(53)

        self.flakes = []

        self.overlay = pygame.Surface(
            (width, height),
            pygame.SRCALPHA
        )

        self.colors = [
            (255, 249, 240),
            (230, 239, 255),
            (247, 226, 250),
            (220, 234, 255)
        ]

        for _ in range(140):

            depth = rng.uniform(0.2, 1.0)

            self.flakes.append({

                "x": rng.uniform(0, width),

                "y": rng.uniform(0, height),

                "depth": depth,

                "size": rng.uniform(
                    0.6, 2.3
                ) * depth,

                "speed": 8 + depth * 24,

                "phase": rng.uniform(
                    0, math.tau
                ),

                "color": rng.choice(
                    self.colors
                )

            })

    def draw(self, surface, time):

        self.overlay.fill((0, 0, 0, 0))

        for flake in self.flakes:

            depth = flake["depth"]
            phase = flake["phase"]

            # Gentle sideways movement
            x = (
                flake["x"]
                + math.sin(
                    time * 0.6 + phase
                ) * 18 * depth
                + time * 3 * depth
            ) % self.w

            # Falling movement
            y = (
                flake["y"]
                + time * flake["speed"]
            ) % (self.h + 20) - 10

            radius = max(
                1, round(flake["size"])
            )

            alpha = int(
                70 + depth * 140
            )

            position = (
                int(x), int(y)
            )

            color = flake["color"]

            # Soft glow for nearby snowflakes
            if depth > 0.7:

                pygame.draw.circle(
                    self.overlay,
                    (*color, alpha // 6),
                    position,
                    radius + 3
                )

                pygame.draw.circle(
                    self.overlay,
                    (*color, alpha // 3),
                    position,
                    radius + 1
                )

            # Snowflake core
            pygame.draw.circle(
                self.overlay,
                (*color, alpha),
                position,
                radius
            )

        surface.blit(
            self.overlay, (0, 0)
        )
