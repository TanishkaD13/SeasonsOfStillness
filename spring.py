
import pygame
import numpy as np


def apply_spring(surface):

    result = surface.copy()

    original = pygame.surfarray.array3d(
        surface
    ).astype(np.float32)

    pixels = original.copy()

    w, h = surface.get_size()

    r = original[:, :, 0]
    g = original[:, :, 1]
    b = original[:, :, 2]

    x = np.arange(w)[:, None] / w
    y = np.arange(h)[None, :] / h

    lum = (
        r * 0.299 +
        g * 0.587 +
        b * 0.114
    )

    # Identify green vegetation
    green_mask = (
        (g > r * 0.98) &
        (g > b * 1.12)
    )

    # Protect turquoise water
    water_mask = (
        (b > r * 1.12) &
        (b > g * 0.78) &
        (y > 0.46) &
        (y < 0.85)
    )

    # Preserve dark tree bark
    bark_mask = (
        (lum < 80) &
        (r > b * 1.08) &
        (g < r * 1.15)
    )

    # Identify flowering canopy
    blossom_mask = (
        green_mask &
        (y < 0.68) &
        ~water_mask &
        ~bark_mask
    )

    # Fresh foreground greenery
    grass_mask = (
        green_mask &
        (y > 0.78) &
        ~water_mask
    )

    # Soft pastel base
    pixels[:, :, 0] = r * 1.03 + 5
    pixels[:, :, 1] = g * 1.02 + 4
    pixels[:, :, 2] = b * 1.05 + 8

    # Natural blossom colour variation
    variation = (
        np.sin(x * 28 + y * 16) *
        np.cos(y * 35 - x * 12)
    )

    shade = variation[blossom_mask]

    brightness = lum[blossom_mask]

    # Pink flowering foliage
    pixels[:, :, 0][blossom_mask] = (
        brightness * 0.90 +
        100 + shade * 18
    )

    pixels[:, :, 1][blossom_mask] = (
        brightness * 0.68 +
        45 + shade * 12
    )

    pixels[:, :, 2][blossom_mask] = (
        brightness * 0.85 +
        85 - shade * 10
    )

    # Fresh spring grass
    pixels[:, :, 0][grass_mask] = (
        r[grass_mask] * 0.95 + 15
    )

    pixels[:, :, 1][grass_mask] = (
        g[grass_mask] * 1.15 + 18
    )

    pixels[:, :, 2][grass_mask] = (
        b[grass_mask] * 1.05 + 12
    )

    # Vibrant turquoise lake
    pixels[:, :, 0][water_mask] = (
        r[water_mask] * 0.92 + 8
    )

    pixels[:, :, 1][water_mask] = (
        g[water_mask] * 1.08 + 10
    )

    pixels[:, :, 2][water_mask] = (
        b[water_mask] * 1.12 + 12
    )

    # Soft peach sunlight
    sunlight = np.exp(
        -(
            ((x - 0.82) / 0.48) ** 2 +
            ((y - 0.30) / 0.35) ** 2
        )
    )

    pixels[:, :, 0] += sunlight * 22
    pixels[:, :, 1] += sunlight * 10
    pixels[:, :, 2] += sunlight * 6

    # Pink reflections in the lake
    reflection = np.exp(
        -((x - 0.78) / 0.20) ** 2
    ) * np.exp(
        -((y - 0.60) / 0.24) ** 2
    )

    pixels[:, :, 0][water_mask] += (
        reflection[water_mask] * 32
    )

    pixels[:, :, 2][water_mask] += (
        reflection[water_mask] * 18
    )

    # Preserve wooden tree texture
    pixels[bark_mask] = (
        original[bark_mask] * 0.90 +
        pixels[bark_mask] * 0.10
    )

    # Final colour enhancement
    brightness = (
        pixels[:, :, 0] * 0.299 +
        pixels[:, :, 1] * 0.587 +
        pixels[:, :, 2] * 0.114
    )

    pixels = (
        brightness[:, :, None] +
        (pixels - brightness[:, :, None])
        * 1.08
    )

    pixels = np.clip(
        pixels, 0, 255
    ).astype(np.uint8)

    pygame.surfarray.blit_array(
        result, pixels
    )

    return result
