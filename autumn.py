
import pygame
import numpy as np


def apply_autumn(surface):

    result = surface.copy()

    pixels = pygame.surfarray.array3d(
        result
    ).astype(np.float32)

    r = pixels[:, :, 0].copy()
    g = pixels[:, :, 1].copy()
    b = pixels[:, :, 2].copy()

    # Identify green and yellow-green vegetation
    foliage_mask = (
        (g > r * 0.98) &
        (g > b * 1.18)
    )

    # Protect turquoise and blue water
    water_mask = (
        (b > r * 1.15) &
        (b > g * 0.78)
    )

    foliage_mask = foliage_mask & ~water_mask

    # Convert vegetation into golden autumn shades
    pixels[:, :, 0][foliage_mask] = (
        g[foliage_mask] * 1.12 + 25
    )

    pixels[:, :, 1][foliage_mask] = (
        g[foliage_mask] * 0.82 + 15
    )

    pixels[:, :, 2][foliage_mask] = (
        b[foliage_mask] * 0.60 + 12
    )

    # Soft cinematic warmth
    pixels[:, :, 0] *= 1.03
    pixels[:, :, 1] *= 0.99
    pixels[:, :, 2] *= 0.94

    # Gentle desaturation
    luminance = (
        pixels[:, :, 0] * 0.299 +
        pixels[:, :, 1] * 0.587 +
        pixels[:, :, 2] * 0.114
    )

    pixels = (
        pixels * 0.90 +
        luminance[:, :, None] * 0.10
    )

    pixels = np.clip(
        pixels, 0, 255
    ).astype(np.uint8)

    pygame.surfarray.blit_array(
        result, pixels
    )

    return result

