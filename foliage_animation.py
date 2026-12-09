
import pygame
import numpy as np


class FoliageAnimation:

    def __init__(self, tree):

        self.w, self.h = tree.get_size()

        self.rgb = pygame.surfarray.array3d(
            tree
        )

        self.alpha = pygame.surfarray.array_alpha(
            tree
        )

        self.x, self.y = np.meshgrid(
            np.arange(self.w),
            np.arange(self.h),
            indexing="ij"
        )

        r = self.rgb[:, :, 0].astype(float)
        g = self.rgb[:, :, 1].astype(float)
        b = self.rgb[:, :, 2].astype(float)

        # Identify green foliage
        self.mask = (
            (g > r * 1.05)
            & (g > b * 1.1)
            & (self.alpha > 0)
            & (self.y < self.h * 0.65)
        )

        # Preserve stationary trunk and branches
        self.base = tree.copy()

        alpha_view = pygame.surfarray.pixels_alpha(
            self.base
        )

        alpha_view[self.mask] = 0

        del alpha_view

        self.leaves = pygame.Surface(
            (self.w, self.h),
            pygame.SRCALPHA,
            32
        )

        pygame.surfarray.blit_array(
            self.leaves,
            self.rgb
        )

        alpha_view = pygame.surfarray.pixels_alpha(
            self.leaves
        )

        alpha_view[:, :] = np.where(
            self.mask,
            self.alpha,
            0
        )

        del alpha_view

    def draw(self, surface, time):

        # Draw stationary tree
        surface.blit(self.base, (0, 0))

        # Animate foliage in horizontal bands
        band_height = 4

        for y in range(
            0,
            int(self.h * 0.65),
            band_height
        ):

            depth = y / (self.h * 0.65)

            wind = (
                np.sin(time * 0.9 + depth * 3)
                * 3
                + np.sin(time * 1.4 + depth * 5)
                * 1.5
            )

            offset = int(
                wind * depth ** 1.5
            )

            rect = pygame.Rect(
                0,
                y,
                self.w,
                min(band_height, self.h - y)
            )

            surface.blit(
                self.leaves,
                (offset, y),
                rect
            )
