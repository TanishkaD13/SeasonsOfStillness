
import pygame
import numpy as np
import random

CHARACTERS = ".:;~+*ox%#@"


def render_ascii(surface, font_size=6):

    w, h = surface.get_size()

    rng = random.Random(42)

    # Finer character texture
    font_size = max(4, font_size - 1)

    font = pygame.font.SysFont(
        "consolas", font_size
    )

    cell_w, cell_h = font.size("M")

    cols = max(1, w // cell_w)
    rows = max(1, h // cell_h)

    small = pygame.transform.smoothscale(
        surface, (cols, rows)
    )

    pixels = pygame.surfarray.array3d(small)

    # Preserve the original detailed artwork
    result = surface.copy()

    texture = pygame.Surface(
        (w, h), pygame.SRCALPHA
    )

    cache = {}

    for row in range(rows):

        for col in range(cols):

            r, g, b = map(
                int, pixels[col, row]
            )

            brightness = (
                0.299 * r
                + 0.587 * g
                + 0.114 * b
            )

            # Preserve deep natural shadows
            if brightness < 30:
                continue

            index = int(
                brightness / 255
                * (len(CHARACTERS) - 1)
            )

            index += rng.choice([-1, 0, 0, 1])

            index = max(
                0,
                min(len(CHARACTERS) - 1, index)
            )

            char = CHARACTERS[index]

            # Luminous character colours
            color = (
                min(255, int(r * 1.35 + 12)),
                min(255, int(g * 1.30 + 12)),
                min(255, int(b * 1.25 + 8))
            )

            key = (char, color)

            if key not in cache:

                cache[key] = font.render(
                    char, True, color
                )

            texture.blit(
                cache[key],
                (col * cell_w, row * cell_h)
            )

    # Blend characters with original artwork
    texture.set_alpha(115)

    result.blit(texture, (0, 0))

    # Gentle cinematic colour enhancement
    image = pygame.surfarray.array3d(
        result
    ).astype(np.float32)

    image[:, :, 0] *= 1.06
    image[:, :, 1] *= 1.04
    image[:, :, 2] *= 1.02

    image = np.clip(
        image, 0, 255
    ).astype(np.uint8)

    return pygame.surfarray.make_surface(image)

