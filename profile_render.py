
import pygame
import time
import config as C

from landscape import create_landscape
from vegetation import add_vegetation
from tree import create_tree
from bark import enhance_bark
from lighting import apply_lighting
from animation import draw_animated_swing
from water_animation import WaterAnimation
from foliage_animation import FoliageAnimation

pygame.init()

pygame.display.set_mode(
    (C.WIDTH, C.HEIGHT),
    pygame.HIDDEN
)

print("Preparing detailed performance test...")

landscape = add_vegetation(
    create_landscape()
)

tree = enhance_bark(create_tree())

water = WaterAnimation(
    C.WIDTH, C.HEIGHT
)

foliage = FoliageAnimation(tree)

operations = {
    "Landscape copy": 0.0,
    "Water animation": 0.0,
    "Swing animation": 0.0,
    "Foliage animation": 0.0,
    "Lighting effects": 0.0
}

frames = 30

for i in range(frames):

    t = i / 60.0

    start = time.perf_counter()

    frame = landscape.copy()

    operations["Landscape copy"] += (
        time.perf_counter() - start
    )

    start = time.perf_counter()

    water.draw(frame, t)

    operations["Water animation"] += (
        time.perf_counter() - start
    )

    start = time.perf_counter()

    draw_animated_swing(frame, t)

    operations["Swing animation"] += (
        time.perf_counter() - start
    )

    start = time.perf_counter()

    foliage.draw(frame, t)

    operations["Foliage animation"] += (
        time.perf_counter() - start
    )

    start = time.perf_counter()

    frame = apply_lighting(frame)

    operations["Lighting effects"] += (
        time.perf_counter() - start
    )

    pygame.event.pump()


print("\n" + "=" * 55)
print("DETAILED RENDERING PERFORMANCE")
print("=" * 55)

total = sum(operations.values())

for name, duration in sorted(
    operations.items(),
    key=lambda item: item[1],
    reverse=True
):

    average = duration / frames * 1000

    percentage = (
        duration / total * 100
        if total > 0 else 0
    )

    print(
        f"{name:<24}"
        f"{average:>10.2f} ms"
        f"{percentage:>10.1f}%"
    )

print("-" * 55)

print(
    f"Total frame time: "
    f"{total / frames * 1000:.2f} ms"
)

print(
    f"Estimated FPS: "
    f"{frames / total:.2f}"
)

print("=" * 55)

pygame.quit()
