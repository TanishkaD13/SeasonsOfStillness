
import pygame
import numpy as np

from functools import lru_cache


@lru_cache(maxsize=2)
def prepare_cinematic(w, h):

    x = np.linspace(
        0, 1, w, dtype=np.float32
    )[:, None]

    y = np.linspace(
        0, 1, h, dtype=np.float32
    )[None, :]

    # Cached atmospheric sunlight
    glow = np.exp(
        -(
            ((x - 0.80) / 0.42) ** 2
            + ((y - 0.32) / 0.35) ** 2
        )
    )

    glow_r = glow * 0.025
    glow_g = glow * 0.015
    glow_b = glow * 0.008

    # Cached cinematic vignette
    distance = (
        ((x - 0.5) / 0.75) ** 2
        + ((y - 0.5) / 0.85) ** 2
    )

    vignette = np.clip(
        1 - distance * 0.07,
        0.90,
        1.0
    )

    return (
        glow_r,
        glow_g,
        glow_b,
        vignette
    )


def apply_cinematic(surface):

    w, h = surface.get_size()

    glow_r, glow_g, glow_b, vignette = (
        prepare_cinematic(w, h)
    )

    result = surface.copy()

    pixels = pygame.surfarray.array3d(
        surface
    ).astype(np.float32)

    pixels *= 1.0 / 255.0

    # Calculate luminance
    lum = (
        pixels[:, :, 0] * 0.299
        + pixels[:, :, 1] * 0.587
        + pixels[:, :, 2] * 0.114
    )

    # Combined contrast and saturation
    pixels *= 0.9964

    adjustment = (
        lum * 0.06 - 0.0282
    )

    pixels += adjustment[:, :, None]

    # Lavender shadows
    shadows = 1.0 - lum

    shadows *= shadows

    pixels[:, :, 0] += shadows * 0.018
    pixels[:, :, 2] += shadows * 0.025

    # Warm illuminated highlights
    highlights = lum * lum * lum

    pixels[:, :, 0] += highlights * 0.035
    pixels[:, :, 1] += highlights * 0.018

    # Apply cached atmospheric sunlight
    pixels[:, :, 0] += glow_r
    pixels[:, :, 1] += glow_g
    pixels[:, :, 2] += glow_b

    # Apply cached vignette
    pixels *= vignette[:, :, None]

    # Convert back to RGB
    pixels *= 255.0

    np.clip(
        pixels, 0, 255, out=pixels
    )

    pygame.surfarray.blit_array(
        result,
        pixels.astype(np.uint8)
    )

    return result
