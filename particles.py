
import pygame
import random
import math


class ParticleAnimation:

    def __init__(self, width, height):

        self.w = width
        self.h = height

        rng = random.Random(84)

        self.particles = []

        self.overlay = pygame.Surface(
            (width, height),
            pygame.SRCALPHA
        )

        for _ in range(45):

            self.particles.append({

                "x": rng.uniform(
                    width * 0.20,
                    width * 0.95
                ),

                "y": rng.uniform(
                    height * 0.15,
                    height * 0.92
                ),

                "size": rng.uniform(
                    0.5, 1.5
                ),

                "speed": rng.uniform(
                    0.2, 0.7
                ),

                "phase": rng.uniform(
                    0, math.tau
                )

            })

    def draw(self, surface, time):

        self.overlay.fill((0, 0, 0, 0))

        for particle in self.particles:

            phase = particle["phase"]
            speed = particle["speed"]

            # Gentle floating movement
            x = particle["x"] + math.sin(
                time * speed + phase
            ) * 12

            y = particle["y"] + math.cos(
                time * speed * 0.7 + phase
            ) * 16

            # Smooth fading and glowing
            glow = (
                math.sin(
                    time * 0.8 + phase
                ) + 1
            ) / 2

            alpha = int(glow * 130)

            radius = max(
                1, int(particle["size"])
            )

            position = (int(x), int(y))

            # Outer soft glow
            pygame.draw.circle(
                self.overlay,
                (255, 215, 125, alpha // 8),
                position,
                radius + 4
            )

            # Inner glow
            pygame.draw.circle(
                self.overlay,
                (255, 229, 158, alpha // 3),
                position,
                radius + 2
            )

            # Golden particle
            pygame.draw.circle(
                self.overlay,
                (255, 242, 190, alpha),
                position,
                radius
            )

        surface.blit(
            self.overlay, (0, 0)
        )
