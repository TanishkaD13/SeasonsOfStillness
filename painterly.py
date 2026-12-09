
import pygame
import numpy as np


class PainterlyTexture:

    def __init__(self, width, height):

        self.w = width
        self.h = height

        rng = np.random.default_rng(64)

        x = np.arange(width)[:, None]
        y = np.arange(height)[None, :]

        # Fine canvas grain
        grain = rng.normal(
            0, 1, (width, height)
        )

        # Woven canvas texture
        canvas = (
            np.sin(x * 2.4) *
            np.sin(y * 2.1)
        )

        # Irregular brushstroke patterns
        strokes = (
            np.sin(
                x * 0.85 +
                y * 0.28 +
                np.sin(y * 0.06) * 2
            )
        )

        # Organic pigment variation
        pigment = (
            np.sin(x * 0.09 + y * 0.07) *
            np.cos(y * 0.11 - x * 0.04)
        )

        # Combine all texture layers
        self.texture = (
            grain * 1.5 +
            canvas * 1.2 +
            strokes * 2.2 +
            pigment * 2.8
        ).astype(np.float32)

    def apply(self, surface):

        result = surface.copy()

        pixels = pygame.surfarray.array3d(
            surface
        ).astype(np.float32)

        # Calculate brightness
        lum = (
            pixels[:, :, 0] * 0.299 +
            pixels[:, :, 1] * 0.587 +
            pixels[:, :, 2] * 0.114
        ) / 255.0

        # Stronger texture in midtones
        strength = (
            0.35 +
            0.65 * np.sin(lum * np.pi)
        )

        texture = (
            self.texture * strength
        )

        # Subtle pigment variations
        pixels[:, :, 0] += texture * 1.05
        pixels[:, :, 1] += texture * 0.95
        pixels[:, :, 2] += texture * 0.85

        # Preserve valid RGB values
        pixels = np.clip(
            pixels, 0, 255
        ).astype(np.uint8)

        pygame.surfarray.blit_array(
            result, pixels
        )

        return result
