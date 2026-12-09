
import pygame
import numpy as np


def apply_winter(surface):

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

    # Original brightness
    lum = (
        r * 0.299 +
        g * 0.587 +
        b * 0.114
    )

    # Preserve dark tree bark
    bark_mask = (
        (lum < 85) &
        (r > b * 1.08) &
        (g < r * 1.15)
    )

    # Identify water
    water_mask = (
        (b > r * 1.12) &
        (b > g * 0.76) &
        (y > 0.46) &
        (y < 0.85)
    )

    # Identify foliage
    foliage_mask = (
        (g > r * 0.98) &
        (g > b * 1.12) &
        ~water_mask &
        ~bark_mask
    )

    # Rich lavender winter base
    pixels[:, :, 0] = (
        r * 0.40 + lum * 0.60
    ) * 0.95 + 18

    pixels[:, :, 1] = (
        g * 0.40 + lum * 0.60
    ) * 0.91 + 15

    pixels[:, :, 2] = (
        b * 0.40 + lum * 0.60
    ) * 1.12 + 35

    # Pink and peach winter sunset
    sunset = np.exp(
        -(
            ((x - 0.82) / 0.55) ** 2 +
            ((y - 0.32) / 0.28) ** 2
        )
    )

    pixels[:, :, 0] += sunset * 46
    pixels[:, :, 1] += sunset * 12
    pixels[:, :, 2] += sunset * 18

    # Lavender and ivory frosted foliage
    frost = (
        lum[foliage_mask] * 0.72 + 85
    )

    warm = sunset[foliage_mask]

    pixels[:, :, 0][foliage_mask] = (
        frost * 0.98 + warm * 30
    )

    pixels[:, :, 1][foliage_mask] = (
        frost * 0.94 + warm * 10
    )

    pixels[:, :, 2][foliage_mask] = (
        frost * 1.13 + 12
    )

    # Rich sapphire and glacier-blue water
    pixels[:, :, 0][water_mask] = (
        lum[water_mask] * 0.65 + 12
    )

    pixels[:, :, 1][water_mask] = (
        lum[water_mask] * 0.95 + 30
    )

    pixels[:, :, 2][water_mask] = (
        lum[water_mask] * 1.18 + 58
    )

    # Pink sunset reflections on water
    reflection = np.exp(
        -((x - 0.78) / 0.19) ** 2
    ) * np.exp(
        -((y - 0.60) / 0.22) ** 2
    )

    pixels[:, :, 0][water_mask] += (
        reflection[water_mask] * 48
    )

    pixels[:, :, 1][water_mask] += (
        reflection[water_mask] * 12
    )

    pixels[:, :, 2][water_mask] += (
        reflection[water_mask] * 18
    )

    # Preserve rich wooden bark
    pixels[:, :, 0][bark_mask] = (
        r[bark_mask] * 0.95 + 12
    )

    pixels[:, :, 1][bark_mask] = (
        g[bark_mask] * 0.85 + 6
    )

    pixels[:, :, 2][bark_mask] = (
        b[bark_mask] * 1.05 + 18
    )

    # Colourful snow-covered foreground
    snow_mask = (
        (y > 0.84) &
        (lum > 65) &
        ~bark_mask &
        ~water_mask
    )

    snow = (
        lum[snow_mask] * 0.50 + 115
    )

    pixels[:, :, 0][snow_mask] = (
        snow + 18
    )

    pixels[:, :, 1][snow_mask] = (
        snow * 0.98 + 5
    )

    pixels[:, :, 2][snow_mask] = (
        snow * 1.08 + 15
    )

    # Preserve warm highlights
    highlight_mask = (
        (lum > 185) &
        (r > b * 1.05) &
        ~foliage_mask &
        ~water_mask
    )

    pixels[highlight_mask] = (
        pixels[highlight_mask] * 0.60 +
        original[highlight_mask] * 0.40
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
        * 1.12
    )

    pixels = np.clip(
        pixels, 0, 255
    ).astype(np.uint8)

    pygame.surfarray.blit_array(
        result, pixels
    )

    return result

