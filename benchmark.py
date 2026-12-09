
import pygame
import time
import config as C

from landscape import create_landscape
from vegetation import add_vegetation
from tree import create_tree
from bark import enhance_bark
from lighting import apply_lighting
from cinematic import apply_cinematic
from painterly import PainterlyTexture
from ascii_renderer import render_ascii
from animation import draw_animated_swing
from water_animation import WaterAnimation
from foliage_animation import FoliageAnimation
from autumn import apply_autumn
from winter import apply_winter
from spring import apply_spring

pygame.init()

pygame.display.set_mode(
    (C.WIDTH, C.HEIGHT),
    pygame.HIDDEN
)

print("Preparing benchmark...")

landscape = add_vegetation(
    create_landscape()
)

tree = enhance_bark(create_tree())

water = WaterAnimation(
    C.WIDTH, C.HEIGHT
)

foliage = FoliageAnimation(tree)

painterly = PainterlyTexture(
    C.WIDTH, C.HEIGHT
)


def base_frame(t):

    frame = landscape.copy()

    water.draw(frame, t)

    draw_animated_swing(frame, t)

    foliage.draw(frame, t)

    return apply_lighting(frame)


sample = base_frame(0)


def benchmark(name, operation, count=10):

    operation(0)

    start = time.perf_counter()

    for i in range(count):

        operation(i / 60)

    elapsed = time.perf_counter() - start

    average = elapsed / count

    fps = 1 / average if average > 0 else 0

    print(
        f"{name:<25}"
        f"{average * 1000:>10.2f} ms"
        f"{fps:>10.1f} FPS"
    )

    pygame.event.pump()


def full_painted_frame(t):

    frame = base_frame(t)

    frame = apply_spring(frame)

    frame = apply_cinematic(frame)

    frame = painterly.apply(frame)

    return frame


def full_ascii_frame(t):

    frame = base_frame(t)

    frame = apply_spring(frame)

    frame = apply_cinematic(frame)

    frame = render_ascii(
        frame,
        font_size=6
    )

    frame = painterly.apply(frame)

    return frame


print("\n" + "=" * 60)
print("SEASONS OF STILLNESS")
print("RENDERING PERFORMANCE TEST")
print("=" * 60)

print(
    f"Resolution: {C.WIDTH} x {C.HEIGHT}"
)

print("-" * 60)

benchmark(
    "Base landscape",
    base_frame
)

benchmark(
    "Autumn transformation",
    lambda t: apply_autumn(sample)
)

benchmark(
    "Winter transformation",
    lambda t: apply_winter(sample)
)

benchmark(
    "Spring transformation",
    lambda t: apply_spring(sample)
)

benchmark(
    "Cinematic grading",
    lambda t: apply_cinematic(sample)
)

benchmark(
    "Painterly texture",
    lambda t: painterly.apply(sample)
)

benchmark(
    "ASCII rendering",
    lambda t: render_ascii(
        sample,
        font_size=6
    )
)

print("-" * 60)

benchmark(
    "Full painted frame",
    full_painted_frame
)

benchmark(
    "Full ASCII frame",
    full_ascii_frame
)

print("=" * 60)
print("Benchmark completed successfully!")

pygame.quit()
