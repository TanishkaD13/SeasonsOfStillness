
import pygame
import numpy as np
import config as C

from functools import lru_cache


@lru_cache(maxsize=2)
def prepare_lighting(w, h, seed):

    x = np.linspace(
        0, 1, w, dtype=np.float32
    )[:, None]

    y = np.linspace(
        0, 1, h, dtype=np.float32
    )[None, :]

    sun_x = 0.76
    sun_y = 0.30

    # Precompute golden-hour sunlight
    distance = (
        ((x - sun_x) / 0.42) ** 2
        + ((y - sun_y) / 0.35) ** 2
    )

    glow = np.exp(-distance * 2)

    # Precompute natural light beams
    rays = np.zeros(
        (w, h), dtype=np.float32
    )

    ray_fade = (
        np.exp(
            -np.maximum(y - sun_y, 0) * 4
        ) * (y > sun_y)
    )

    for angle, width, strength in [
        (-0.28, 0.035, 0.55),
        (-0.12, 0.045, 0.85),
        (0.08, 0.055, 0.65),
        (0.23, 0.035, 0.40)
    ]:

        center = sun_x + angle * (
            y - sun_y
        )

        beam = np.exp(
            -((x - center) / width) ** 2
        )

        rays += beam * ray_fade * strength

    # Combine sunlight and rays
    light = np.empty(
        (w, h, 3), dtype=np.float32
    )

    light[:, :, 0] = glow * 38 + rays * 14
    light[:, :, 1] = glow * 28 + rays * 11
    light[:, :, 2] = glow * 10 + rays * 5

    # Precompute lake reflections
    reflection = (
        np.exp(
            -((x - 0.76) / 0.15) ** 2
        )
        * ((y > 0.46) & (y < 0.83))
    )

    reflection_rgb = np.empty(
        (w, h, 3), dtype=np.float32
    )

    reflection_rgb[:, :, 0] = reflection * 13
    reflection_rgb[:, :, 1] = reflection * 10
    reflection_rgb[:, :, 2] = reflection * 4

    # Precompute cinematic vignette
    vignette = 1 - 0.20 * (
        ((x - 0.5) / 0.7) ** 2
        + ((y - 0.5) / 0.8) ** 2
    )

    vignette = np.clip(
        vignette, 0.75, 1
    )

    # Combine vignette and colour grading
    grading = (
        vignette[:, :, None]
        * np.array(
            [1.05, 1.02, 0.98],
            dtype=np.float32
        )
    )

    # Precompute stationary film grain
    rng = np.random.default_rng(seed)

    grain = rng.normal(
        0, 0.9, (w, h, 1)
    ).astype(np.float32)

    return (
        light,
        reflection_rgb,
        grading,
        grain
    )


def apply_lighting(surface):

    w, h = surface.get_size()

    light, reflection, grading, grain = (
        prepare_lighting(w, h, C.SEED)
    )

    pixels = pygame.surfarray.array3d(
        surface
    ).astype(np.float32)

    # Apply cached sunlight and beams
    pixels += light

    # Dynamic shadow recovery
    brightness = (
        pixels[:, :, 0]
        + pixels[:, :, 1]
        + pixels[:, :, 2]
    ) / 3.0

    shadows = np.clip(
        1 - brightness / 85,
        0, 1
    )

    pixels[:, :, 0] += shadows * 12
    pixels[:, :, 1] += shadows * 9
    pixels[:, :, 2] += shadows * 5

    # Apply cached lake reflections
    pixels += reflection

    # Apply cached vignette and grading
    pixels *= grading

    # Apply cached film grain
    pixels += grain

    # Convert back to RGB
    np.clip(
        pixels, 0, 255, out=pixels
    )

    return pygame.surfarray.make_surface(
        pixels.astype(np.uint8)
    )
