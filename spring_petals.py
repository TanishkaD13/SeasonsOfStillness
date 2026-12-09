
import pygame
import random
import math


class SpringPetals:

    def __init__(self, width, height):

        self.w = width
        self.h = height

        rng = random.Random(57)

        self.petals = []

        self.overlay = pygame.Surface(
            (width, height),
            pygame.SRCALPHA
        )

        self.colors = [
            (255, 192, 215),
            (246, 159, 193),
            (255, 221, 232),
            (211, 180, 235),
            (255, 240, 225),
            (230, 125, 170)
        ]

        for _ in range(65):

            self.petals.append({

                "x": rng.uniform(0, width),

                "y": rng.uniform(0, height),

                "size": rng.uniform(1.5, 4),

                "speed": rng.uniform(5, 17),

                "phase": rng.uniform(
                    0, math.tau
                ),

                "rotation": rng.uniform(
                    0.3, 1.2
                ),

                "color": rng.choice(
                    self.colors
                )

            })

    def draw(self, surface, time):

        self.overlay.fill((0, 0, 0, 0))

        for petal in self.petals:

            phase = petal["phase"]

            # Gentle drifting movement
            x = (
                petal["x"]
                + math.sin(
                    time * 0.55 + phase
                ) * 25
                + time * 2
            ) % self.w

            # Slow falling movement
            y = (
                petal["y"]
                + time * petal["speed"]
            ) % (self.h + 20) - 10

            # Rotating petal
            angle = (
                time * petal["rotation"]
                + phase
            )

            size = petal["size"]

            color = petal["color"]

            points = []

            # Rounded organic petal shape
            for i in range(12):

                a = i * math.tau / 12

                px = math.cos(a) * size

                py = math.sin(a) * size * 0.55

                rx = (
                    px * math.cos(angle)
                    - py * math.sin(angle)
                )

                ry = (
                    px * math.sin(angle)
                    + py * math.cos(angle)
                )

                points.append((
                    int(x + rx),
                    int(y + ry)
                ))

            # Draw pastel petal
            pygame.draw.polygon(
                self.overlay,
                (*color, 210),
                points
            )

            # Delicate illuminated highlight
            pygame.draw.circle(
                self.overlay,
                (255, 239, 245, 180),
                (int(x), int(y)),
                1
            )

        surface.blit(
            self.overlay, (0, 0)
        )
