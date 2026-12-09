
import pygame
import random
import math


class WaterAnimation:

    def __init__(self, width, height):

        self.w = width
        self.h = height

        rng = random.Random(42)

        self.ripples = []

        for _ in range(450):

            x = rng.uniform(0, width)

            y = rng.uniform(
                height * 0.47,
                height * 0.78
            )

            depth = (
                y - height * 0.46
            ) / (height * 0.37)

            length = rng.uniform(
                1, 3 + depth * 12
            )

            self.ripples.append({
                "x": x,
                "y": y,
                "length": length,
                "phase": rng.uniform(
                    0, math.tau
                ),
                "speed": rng.uniform(
                    0.4, 1.4
                )
            })

        self.overlay = pygame.Surface(
            (width, height),
            pygame.SRCALPHA
        )

    def draw(self, surface, time):

        self.overlay.fill((0, 0, 0, 0))

        for ripple in self.ripples:

            x = ripple["x"]
            y = ripple["y"]

            phase = ripple["phase"]
            speed = ripple["speed"]

            # Gentle horizontal movement
            movement = math.sin(
                time * speed + phase
            ) * 3

            px = int(x + movement)
            py = int(y)

            # Smooth shimmering effect
            shimmer = (
                math.sin(
                    time * speed + phase
                ) + 1
            ) / 2

            # Stronger golden reflections
            # near the sunlight
            sunlight = math.exp(
                -(
                    (x / self.w - 0.76)
                    / 0.18
                ) ** 2
            )

            alpha = int(
                shimmer * (15 + sunlight * 70)
            )

            if sunlight > 0.4:

                color = (
                    240, 222, 156, alpha
                )

            else:

                color = (
                    130, 195, 174, alpha
                )

            length = int(
                ripple["length"]
                * (0.6 + shimmer * 0.4)
            )

            pygame.draw.line(
                self.overlay,
                color,
                (px, py),
                (px + length, py),
                1
            )

        surface.blit(
            self.overlay, (0, 0)
        )
