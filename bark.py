
import pygame
import numpy as np


def enhance_bark(tree):

    w, h = tree.get_size()

    # Preserve original colours and transparency
    pixels = pygame.surfarray.array3d(
        tree
    ).astype(np.float32)

    original_alpha = pygame.surfarray.array_alpha(
        tree
    ).copy()

    x, y = np.meshgrid(
        np.arange(w),
        np.arange(h),
        indexing="ij"
    )

    r = pixels[:, :, 0]
    g = pixels[:, :, 1]
    b = pixels[:, :, 2]

    # Identify wooden areas only
    mask = (
        (original_alpha > 0)
        & (r >= g)
        & (g >= b)
        & (g < 90)
    )

    # Organic curved bark grooves
    curve = (
        x
        + np.sin(y * 0.035) * 3
        + np.sin(y * 0.012) * 6
    )

    grooves = (
        np.sin(curve * 1.3)
        + np.sin(curve * 0.57)
        + np.sin(curve * 2.1)
    ) / 3

    texture = grooves * 13

    # Natural golden bark highlights
    highlight = (
        np.sin(curve * 0.24) * 0.5 + 0.5
    ) * 15

    rng = np.random.default_rng(42)

    grain = rng.normal(0, 3, (w, h))

    pixels[:, :, 0][mask] += (
        17 + texture + highlight + grain
    )[mask]

    pixels[:, :, 1][mask] += (
        10 + texture * 0.7 + highlight * 0.6
    )[mask]

    pixels[:, :, 2][mask] += (
        5 + texture * 0.4
    )[mask]

    pixels = np.clip(
        pixels, 0, 255
    ).astype(np.uint8)

    # Create a transparent surface
    result = pygame.Surface(
        (w, h), pygame.SRCALPHA, 32
    )

    # Apply enhanced RGB colours
    pygame.surfarray.blit_array(
        result, pixels
    )

    # Restore original transparency
    alpha_view = pygame.surfarray.pixels_alpha(
        result
    )

    alpha_view[:, :] = original_alpha

    del alpha_view

    return result
