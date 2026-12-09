
import pygame
import os
import config as C

from lighting import apply_lighting
from landscape import create_landscape
from tree import create_tree
from vegetation import add_vegetation
from ascii_renderer import render_ascii
from bark import enhance_bark
from animation import draw_animated_swing
from water_animation import WaterAnimation
from foliage_animation import FoliageAnimation
from particles import ParticleAnimation
from autumn import apply_autumn
from autumn_leaves import AutumnLeaves

# Initialize Pygame
pygame.init()

screen = pygame.display.set_mode(
    (C.WIDTH, C.HEIGHT)
)

pygame.display.set_caption(
    "Seasons of Stillness - Summer"
)

clock = pygame.time.Clock()

os.makedirs("output", exist_ok=True)

# Generate landscape
print("Generating landscape...")

landscape = create_landscape()
landscape = add_vegetation(landscape)

# Generate willow tree
print("Generating willow tree...")

tree = enhance_bark(create_tree())

# Initialize animation engines
print("Initializing water animation...")

water = WaterAnimation(
    C.WIDTH, C.HEIGHT
)

print("Initializing foliage animation...")

foliage = FoliageAnimation(tree)

print("Initializing golden particles...")

particles = ParticleAnimation(
    C.WIDTH, C.HEIGHT
)

print("Initializing autumn leaves...")

autumn_leaves = AutumnLeaves(
    C.WIDTH, C.HEIGHT
)

# Default season
current_season = "summer"


# Generate animated artwork
def create_frame(time):

    frame = landscape.copy()

    # Water reflections
    water.draw(frame, time)

    # Moving wooden swing
    draw_animated_swing(frame, time)

    # Swaying willow leaves
    foliage.draw(frame, time)

    # Cinematic lighting
    frame = apply_lighting(frame)

    # Autumn transformation
    if current_season == "autumn":

        frame = apply_autumn(frame)

        # Falling autumn leaves
        autumn_leaves.draw(frame, time)

    # Floating golden particles
    particles.draw(frame, time)

    return frame


# Generate initial artwork
scene = create_frame(0)

print("Generating hybrid ASCII artwork...")

ascii_cache = render_ascii(
    scene, font_size=6
)

ascii_mode = True
animation_enabled = True

elapsed_time = 0.0
last_ascii_update = -1.0

screen.blit(ascii_cache, (0, 0))
pygame.display.flip()

print("\nAnimation engine ready!")
print("Swing animation active!")
print("Water animation active!")
print("Foliage animation active!")
print("Golden particles active!")
print("Autumn transformation available!")
print("Falling autumn leaves available!")

print("\nCONTROLS")
print("1 - Summer")
print("2 - Autumn")
print("SPACE - Pause or resume")
print("A - Switch visual modes")
print("S - Save artwork")
print("ESC or Q - Exit")

# Main animation loop
running = True

while running:

    dt = clock.tick(C.FPS) / 1000.0

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        if event.type == pygame.KEYDOWN:

            if event.key in (
                pygame.K_ESCAPE,
                pygame.K_q
            ):

                running = False

            elif event.key == pygame.K_1:

                current_season = "summer"

                last_ascii_update = -1.0

                pygame.display.set_caption(
                    "Seasons of Stillness - Summer"
                )

                print("Season: Summer")

            elif event.key == pygame.K_2:

                current_season = "autumn"

                last_ascii_update = -1.0

                pygame.display.set_caption(
                    "Seasons of Stillness - Autumn"
                )

                print("Season: Autumn")

            elif event.key == pygame.K_SPACE:

                animation_enabled = (
                    not animation_enabled
                )

                print(
                    "Animation resumed"
                    if animation_enabled
                    else "Animation paused"
                )

            elif event.key == pygame.K_a:

                ascii_mode = not ascii_mode

                last_ascii_update = -1.0

                print(
                    "Hybrid ASCII mode"
                    if ascii_mode
                    else "Original mode"
                )

            elif event.key == pygame.K_s:

                mode = (
                    "ascii"
                    if ascii_mode
                    else "original"
                )

                filename = (
                    f"output/{current_season}_{mode}.png"
                )

                pygame.image.save(
                    screen, filename
                )

                print(f"Saved: {filename}")

    if not running:

        break

    if animation_enabled:

        elapsed_time += dt

    # Render artwork
    if ascii_mode:

        if elapsed_time - last_ascii_update >= 0.1:

            frame = create_frame(elapsed_time)

            ascii_cache = render_ascii(
                frame, font_size=6
            )

            last_ascii_update = elapsed_time

        screen.blit(ascii_cache, (0, 0))

    else:

        frame = create_frame(elapsed_time)

        screen.blit(frame, (0, 0))

    pygame.display.flip()

pygame.quit()










