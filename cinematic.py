
import pygame
import numpy as np


def apply_cinematic(surface):

    result = surface.copy()

    pixels = pygame.surfarray.array3d(
        surface
    ).astype(np.float32) / 255.0

    w, h = surface.get_size()

    x = np.linspace(0, 1, w)[:, None]
    y = np.linspace(0, 1, h)[None, :]

    # Calculate luminance
    lum = (
        pixels[:, :, 0] * 0.299 +
        pixels[:, :, 1] * 0.587 +
        pixels[:, :, 2] * 0.114
    )

    # Gentle cinematic contrast
    pixels = (
        pixels - 0.5
    ) * 1.06 + 0.5

    # Soften excessive saturation
    pixels = (
        lum[:, :, None] +
        (pixels - lum[:, :, None]) * 0.94
    )

    # Subtle lavender shadows
    shadows = (1 - lum) ** 2

    pixels[:, :, 0] += shadows * 0.018
    pixels[:, :, 2] += shadows * 0.025

    # Warm illuminated highlights
    highlights = lum ** 3

    pixels[:, :, 0] += highlights * 0.035
    pixels[:, :, 1] += highlights * 0.018

    # Soft atmospheric sunlight
    glow = np.exp(
        -(
            ((x - 0.80) / 0.42) ** 2 +
            ((y - 0.32) / 0.35) ** 2
        )
    )

    pixels[:, :, 0] += glow * 0.025
    pixels[:, :, 1] += glow * 0.015
    pixels[:, :, 2] += glow * 0.008

    # Subtle cinematic vignette
    distance = (
        ((x - 0.5) / 0.75) ** 2 +
        ((y - 0.5) / 0.85) ** 2
    )

    vignette = np.clip(
        1 - distance * 0.07,
        0.90,
        1.0
    )

    pixels *= vignette[:, :, None]

    # Convert back to RGB
    pixels = np.clip(
        pixels * 255,
        0,
        255
    ).astype(np.uint8)

    pygame.surfarray.blit_array(
        result, pixels
    )

    return result
