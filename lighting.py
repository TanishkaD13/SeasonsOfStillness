
import pygame
import numpy as np
import config as C


def apply_lighting(surface):

    w, h = surface.get_size()

    pixels = pygame.surfarray.array3d(
        surface
    ).astype(np.float32)

    x, y = np.meshgrid(
        np.linspace(0, 1, w),
        np.linspace(0, 1, h),
        indexing="ij"
    )

    # Soft golden-hour sunlight
    sun_x = 0.76
    sun_y = 0.30

    distance = (
        ((x - sun_x) / 0.42) ** 2
        + ((y - sun_y) / 0.35) ** 2
    )

    glow = np.exp(-distance * 2)

    pixels[:, :, 0] += glow * 38
    pixels[:, :, 1] += glow * 28
    pixels[:, :, 2] += glow * 10

    # Soft natural light beams
    rays = np.zeros((w, h))

    for angle, width, strength in [
        (-0.28, 0.035, 0.55),
        (-0.12, 0.045, 0.85),
        (0.08, 0.055, 0.65),
        (0.23, 0.035, 0.40)
    ]:

        center = sun_x + angle * (y - sun_y)

        beam = np.exp(
            -((x - center) / width) ** 2
        )

        beam *= np.exp(
            -np.maximum(y - sun_y, 0) * 4
        )

        beam *= (y > sun_y)

        rays += beam * strength

    pixels[:, :, 0] += rays * 14
    pixels[:, :, 1] += rays * 11
    pixels[:, :, 2] += rays * 5

    # Warm shadow recovery
    brightness = np.mean(pixels, axis=2)

    shadows = np.clip(
        1 - brightness / 85,
        0, 1
    )

    pixels[:, :, 0] += shadows * 12
    pixels[:, :, 1] += shadows * 9
    pixels[:, :, 2] += shadows * 5

    # Golden reflection across the lake
    reflection = np.exp(
        -((x - 0.76) / 0.15) ** 2
    )

    reflection *= (
        (y > 0.46) & (y < 0.83)
    )

    pixels[:, :, 0] += reflection * 13
    pixels[:, :, 1] += reflection * 10
    pixels[:, :, 2] += reflection * 4

    # Gentle cinematic vignette
    vignette = 1 - 0.20 * (
        ((x - 0.5) / 0.7) ** 2
        + ((y - 0.5) / 0.8) ** 2
    )

    vignette = np.clip(
        vignette, 0.75, 1
    )

    pixels *= vignette[:, :, None]

    # Warm cinematic colour grading
    pixels[:, :, 0] *= 1.05
    pixels[:, :, 1] *= 1.02
    pixels[:, :, 2] *= 0.98

    # Subtle film grain
    rng = np.random.default_rng(C.SEED)

    grain = rng.normal(
        0, 0.9, (w, h, 1)
    )

    pixels += grain

    pixels = np.clip(
        pixels, 0, 255
    ).astype(np.uint8)

    return pygame.surfarray.make_surface(
        pixels
    )
